/**
 * Mock Validator for Cardano SDKs
 * Simulates the behavior of Lucid and Mesh to validate transaction construction.
 */

const fs = require('fs');
const path = require('path');

const scenario = JSON.parse(process.env.SCENARIO);
const sdkType = process.env.SDK_TYPE;

// Mock implementations
const MockLucid = {
    newTx: () => {
        let selectedUtxos = [];
        let outputs = [];
        return {
            collectFrom: (utxos) => {
                selectedUtxos = [...selectedUtxos, ...utxos];
                return this.tx;
            },
            payToAddress: (addr, assets) => {
                outputs.push({ addr, assets });
                return this.tx;
            },
            complete: async () => {
                const totalIn = selectedUtxos.reduce((acc, u) => acc + BigInt(u.lovelace), 0n);
                const totalOut = outputs.reduce((acc, o) => acc + BigInt(o.assets.lovelace), 0n);
                return {
                    inputs: selectedUtxos,
                    outputs: outputs,
                    isValid: totalIn >= (totalOut + 200000n) // 0.2 ADA fee buffer
                };
            }
        };
    }
};

const MockMesh = {
    Transaction: class {
        constructor() {
            this.inputs = [];
            this.outputs = [];
        }
        from(utxos) {
            this.inputs = [...this.inputs, ...utxos];
            return this;
        }
        sendLovelace(addr, amount) {
            this.outputs.push({ addr, lovelace: amount });
            return this;
        }
        async build() {
            const totalIn = this.inputs.reduce((acc, u) => acc + BigInt(u.lovelace), 0n);
            const totalOut = this.outputs.reduce((acc, o) => acc + BigInt(o.lovelace), 0n);
            if (totalIn < (totalOut + 200000n)) throw new Error("Inadequate funds");
            return { inputs: this.inputs, outputs: this.outputs };
        }
    }
};

// Execution context
async function run() {
    const codePath = process.argv[2];
    const userCode = fs.readFileSync(codePath, 'utf8');
    
    // Wrap code to inject mocks
    const wrappedCode = `
        const { Lucid, Transaction } = mocks;
        async function test() {
            ${userCode}
        }
        test().then(res => console.log(JSON.stringify(res))).catch(err => {
            console.error(err.message);
            process.exit(1);
        });
    `;

    const mocks = sdkType === 'lucid' ? { Lucid: MockLucid } : { Transaction: MockMesh.Transaction };
    
    try {
        eval(wrappedCode);
    } catch (e) {
        console.error(e.message);
        process.exit(1);
    }
}

run();
