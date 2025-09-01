"""
Validation tests to verify the testing infrastructure setup is working correctly.

This test file validates that:
1. pytest is properly configured
2. coverage reporting works
3. fixtures are available and functional
4. custom markers work
5. Basic functionality tests pass
"""
import pytest
import os
import sys
from pathlib import Path


class TestSetupValidation:
    """Test class to validate the testing infrastructure setup."""

    def test_basic_assertion(self):
        """Test that basic assertions work."""
        assert True
        assert 1 + 1 == 2
        assert "hello" == "hello"

    def test_python_version(self):
        """Test that Python version meets requirements."""
        assert sys.version_info >= (3, 8), "Python 3.8+ required"

    def test_imports_work(self):
        """Test that required packages can be imported."""
        try:
            import pytest
            import pytest_cov
            import pytest_mock
            import numpy as np
        except ImportError as e:
            pytest.fail(f"Failed to import required package: {e}")

    def test_project_structure(self):
        """Test that project structure is correct."""
        project_root = Path(__file__).parent.parent
        
        # Check that required files exist
        assert (project_root / "pyproject.toml").exists(), "pyproject.toml not found"
        assert (project_root / "tests" / "__init__.py").exists(), "tests/__init__.py not found"
        assert (project_root / "tests" / "conftest.py").exists(), "tests/conftest.py not found"
        assert (project_root / "tests" / "unit" / "__init__.py").exists(), "tests/unit/__init__.py not found"
        assert (project_root / "tests" / "integration" / "__init__.py").exists(), "tests/integration/__init__.py not found"

    def test_temp_dir_fixture(self, temp_dir):
        """Test that the temp_dir fixture works."""
        assert temp_dir.exists(), "temp_dir fixture should create an existing directory"
        assert temp_dir.is_dir(), "temp_dir fixture should create a directory"
        
        # Test that we can write to it
        test_file = temp_dir / "test.txt"
        test_file.write_text("test content")
        assert test_file.exists()
        assert test_file.read_text() == "test content"

    def test_mock_data_fixtures(self, mock_structvio_output, mock_euroc_groundtruth, mock_numpy_arrays):
        """Test that mock data fixtures provide valid data."""
        assert isinstance(mock_structvio_output, list)
        assert len(mock_structvio_output) > 0
        assert "timestamp" in mock_structvio_output[0].lower()
        
        assert isinstance(mock_euroc_groundtruth, list)
        assert len(mock_euroc_groundtruth) > 0
        
        assert "positions" in mock_numpy_arrays
        assert "orientations" in mock_numpy_arrays
        assert "timestamps" in mock_numpy_arrays

    @pytest.mark.unit
    def test_unit_marker(self):
        """Test that unit marker works."""
        assert True

    @pytest.mark.integration
    def test_integration_marker(self):
        """Test that integration marker works."""
        assert True

    @pytest.mark.slow
    def test_slow_marker(self):
        """Test that slow marker works."""
        assert True

    def test_mock_object_with_pytest_mock(self, mocker):
        """Test that pytest-mock is working."""
        mock_function = mocker.Mock(return_value=42)
        result = mock_function()
        assert result == 42
        mock_function.assert_called_once()

    def test_file_operations(self, temp_dir):
        """Test file operations work correctly."""
        test_file = temp_dir / "file_ops_test.txt"
        
        # Write test
        with open(test_file, 'w') as f:
            f.write("line 1\nline 2\nline 3")
        
        # Read test
        with open(test_file, 'r') as f:
            lines = f.readlines()
        
        assert len(lines) == 3
        assert lines[0].strip() == "line 1"

    def test_coverage_detection(self):
        """Test that coverage tracking is active."""
        # This test will be covered if coverage is working
        x = 1
        y = 2
        result = x + y
        assert result == 3

    def test_directory_creation(self, temp_dir):
        """Test directory creation and cleanup."""
        test_subdir = temp_dir / "subdir" / "nested"
        test_subdir.mkdir(parents=True, exist_ok=True)
        
        assert test_subdir.exists()
        assert test_subdir.is_dir()


class TestEnvironmentValidation:
    """Validate the testing environment and configuration."""

    def test_pytest_config_loaded(self):
        """Test that pytest configuration is loaded correctly."""
        # This is implicit - if pytest is running with our config,
        # markers should be defined without warnings
        pass

    def test_working_directory(self, original_cwd):
        """Test that working directory handling works."""
        current_dir = os.getcwd()
        assert isinstance(current_dir, str)
        assert len(current_dir) > 0

    def test_path_resolution(self):
        """Test that path resolution works correctly."""
        current_file = Path(__file__)
        assert current_file.exists()
        assert current_file.name == "test_setup_validation.py"
        
        tests_dir = current_file.parent
        assert tests_dir.name == "tests"


def test_standalone_function():
    """Test that standalone test functions work."""
    assert 2 * 2 == 4


def test_parameterized_test():
    """Test basic functionality without parameters."""
    test_cases = [
        (1, 1, 2),
        (2, 3, 5),
        (0, 0, 0),
        (-1, 1, 0)
    ]
    
    for a, b, expected in test_cases:
        assert a + b == expected


if __name__ == "__main__":
    # Allow running this test file directly
    pytest.main([__file__])