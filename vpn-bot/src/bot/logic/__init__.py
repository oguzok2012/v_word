"""This package is used for a bot logic implementation."""
from .help import help_router
from .start import start_router
from .get_key import get_key_router

routers = (start_router, help_router, get_key_router)
