# coding: utf-8
import warnings
from .client import Client as MainClient
from .client import (
    ClientException,
    ConnectionRefused,
    EmptyResponse,
    BadRequest,
    InvalidAPIKey
)

# dao_address was present in the original ropsten client and is also in the main client.
# Keeping it here for compatibility if any code specifically imports it from client.ropsten.
dao_address = '0xbb9bc244d798123fde783fcc1c72d3bb8c189413'

def Client(address, api_key=''):
    """
    Initializes a client for the Ropsten testnet using the main Etherscan API V2 client.

    This Ropsten-specific client is deprecated. Users should transition to importing
    Client directly from `etherscan.client` and specifying `chain_id=3`.
    """
    warnings.warn(
        "The Client in etherscan.client.ropsten is deprecated and will be removed in a future version. "
        "Please use `from etherscan.client import Client` and initialize with `chain_id=3` for Ropsten.",
        DeprecationWarning,
        stacklevel=2
    )
    return MainClient(address=address, chain_id=3, api_key=api_key)

# Ensure that only explicitly re-defined or imported names are available.
# All other constants and the old Client class from the original client.ropsten.py are now gone.
__all__ = ['Client', 'ClientException', 'ConnectionRefused', 'EmptyResponse', 'BadRequest', 'InvalidAPIKey', 'dao_address']
