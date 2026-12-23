from opshin.prelude import *

@dataclass
class OwnerOnly(Datum):
    owner: bytes

@dataclass
class OwnerAndCosigner(Datum):
    owner: bytes
    cosigner: bytes

def validator(datum: Union[OwnerOnly, OwnerAndCosigner], redeemer: None, context: ScriptContext) -> None:
    sig = context.tx_info.signatories
    if isinstance(datum, OwnerOnly):
        assert datum.owner in sig, "Owner signature missing"
    elif isinstance(datum, OwnerAndCosigner):
        assert datum.owner in sig, "Owner signature missing"
        assert datum.cosigner in sig, "Cosigner signature missing"
    else:
        assert False, "Unknown datum type"
