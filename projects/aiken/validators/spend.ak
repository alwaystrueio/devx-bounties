use cardano/transaction.{OutputReference, Transaction, Placeholder}
use cardano/address.{VerificationKeyHash}

pub type Datum {
  OwnerOnly { owner: VerificationKeyHash }
  OwnerAndCosigner { owner: VerificationKeyHash, cosigner: VerificationKeyHash }
}

validator spend {
  spend(datum: Option<Datum>, _redeemer: Data, _utxo: OutputReference, self: Transaction) {
    expect Some(d) = datum
    when d is {
      OwnerOnly { owner } -> 
        list.has(self.extra_signatories, owner)
      OwnerAndCosigner { owner, cosigner } -> 
        list.has(self.extra_signatories, owner) && list.has(self.extra_signatories, cosigner)
    }
  }
}
