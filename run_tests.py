"""
Test Runner for IT Dashboard
Executes all test cases and generates test report
"""
import pytest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

if __name__ == '__main__':
    # Run pytest with verbose output and detailed report
    args = [
        '-v',  # Verbose
        '--tb=short',  # Short traceback format
        '--color=yes',  # Colored output
        '-s',  # Show print statements
        'tests/',  # Test directory
    ]
    
    exit_code = pytest.main(args)
    sys.exit(exit_code)
"""
Test Runner for IT Dashboard
Executes all test cases and generates test report
"""
import pytest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

if __name__ == '__main__':
    # Run pytest with verbose output and detailed report
    args = [
        '-v',  # Verbose
        '--tb=short',  # Short traceback format
        '--color=yes',  # Colored output
        '-s',  # Show print statements
        'tests/',  # Test directory
    ]
    
    exit_code = pytest.main(args)
    sys.exit(exit_code)
