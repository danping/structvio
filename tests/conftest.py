"""
Shared pytest fixtures for the StructVIO testing suite.
"""
import tempfile
import shutil
import os
from pathlib import Path
import pytest
import numpy as np


@pytest.fixture
def temp_dir():
    """Create a temporary directory that is cleaned up after the test."""
    temp_path = tempfile.mkdtemp()
    yield Path(temp_path)
    shutil.rmtree(temp_path)


@pytest.fixture
def sample_data_dir(temp_dir):
    """Create a sample data directory with test files."""
    data_dir = temp_dir / "sample_data"
    data_dir.mkdir()
    return data_dir


@pytest.fixture
def mock_structvio_output():
    """Generate mock StructVIO output data for testing."""
    return [
        "# timestamp_sec timestamp_nsec frame_id tx ty tz qx qy qz qw vx vy vz bax bay baz bgx bgy bgz",
        "0 100000000 1 0.0 0.0 0.0 0.0 0.0 0.0 1.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0",
        "0 200000000 2 0.1 0.0 0.0 0.0 0.0 0.0 1.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0",
        "0 300000000 3 0.2 0.0 0.0 0.0 0.0 0.0 1.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0"
    ]


@pytest.fixture
def mock_euroc_groundtruth():
    """Generate mock EuRoC groundtruth data for testing."""
    return [
        "#timestamp,p_RS_R_x [m],p_RS_R_y [m],p_RS_R_z [m],q_RS_w [],q_RS_x [],q_RS_y [],q_RS_z []",
        "1403636579763555584,5.717570e-01,-1.110223e-16,8.200000e-02,6.123233995736766e-17,1.000000e+00,0.000000e+00,0.000000e+00",
        "1403636579813555456,5.717570e-01,-2.220446e-16,8.200000e-02,6.123233995736766e-17,1.000000e+00,0.000000e+00,0.000000e+00"
    ]


@pytest.fixture
def mock_tum_trajectory():
    """Generate mock TUM trajectory data for testing."""
    return [
        "# timestamp tx ty tz qx qy qz qw",
        "1403636579.763555584 0.5717570 0.0 0.082 0.0 0.0 0.0 1.0",
        "1403636579.813555456 0.5717570 0.0 0.082 0.0 0.0 0.0 1.0"
    ]


@pytest.fixture
def mock_trajectory_file(temp_dir, mock_structvio_output):
    """Create a mock trajectory file for testing."""
    trajectory_file = temp_dir / "test_trajectory.txt"
    with open(trajectory_file, 'w') as f:
        f.write('\n'.join(mock_structvio_output))
    return trajectory_file


@pytest.fixture
def mock_groundtruth_file(temp_dir, mock_euroc_groundtruth):
    """Create a mock groundtruth file for testing."""
    gt_file = temp_dir / "groundtruth.csv"
    with open(gt_file, 'w') as f:
        f.write('\n'.join(mock_euroc_groundtruth))
    return gt_file


@pytest.fixture
def mock_numpy_arrays():
    """Provide mock numpy arrays for testing mathematical operations."""
    return {
        'positions': np.array([[0.0, 0.0, 0.0], [0.1, 0.0, 0.0], [0.2, 0.0, 0.0]]),
        'orientations': np.array([[1.0, 0.0, 0.0, 0.0], [1.0, 0.0, 0.0, 0.0], [1.0, 0.0, 0.0, 0.0]]),
        'timestamps': np.array([0.1, 0.2, 0.3])
    }


@pytest.fixture
def original_cwd():
    """Preserve and restore the current working directory."""
    original_dir = os.getcwd()
    yield original_dir
    os.chdir(original_dir)


@pytest.fixture
def empty_file(temp_dir):
    """Create an empty file for testing file operations."""
    empty_file_path = temp_dir / "empty.txt"
    empty_file_path.touch()
    return empty_file_path


@pytest.fixture
def invalid_trajectory_file(temp_dir):
    """Create an invalid trajectory file for error testing."""
    invalid_file = temp_dir / "invalid_trajectory.txt"
    with open(invalid_file, 'w') as f:
        f.write("This is not valid trajectory data\n")
        f.write("123 abc def\n")
    return invalid_file