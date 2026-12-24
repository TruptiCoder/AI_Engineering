# __init__.py is a special python file that tell python that a directory should be treated as Python package

# Exposing functions directly
from .variables import show_variables

# defining package metadata
__version__ = "1.0.0"

print("Basics package initialized!")

def main() -> None:
    print("Hello from basics!")
