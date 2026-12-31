
# Python Installation and Verification

import sys
import platform

print("===== PYTHON INFORMATION =====")

# Python version
print("Python Version:", sys.version)

# Python executable location
print("Python Executable:", sys.executable)

# Operating system
print("Operating System:", platform.system())

# System architecture
print("Architecture:", platform.architecture()[0])

# Python installation prefix
print("Python Prefix:", sys.prefix)

# Base Python installation
print("Base Prefix:", sys.base_prefix)

# Check virtual environment
if sys.prefix != sys.base_prefix:
    print("Virtual Environment: Active")
else:
    print("Virtual Environment: Not Active")
