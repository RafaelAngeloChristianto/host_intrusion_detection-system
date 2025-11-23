"""
Unit tests for monitoring modules
"""

import unittest
from unittest.mock import Mock, patch
from monitors.file_monitor import FileIntegrityHandler
from monitors.process_monitor import ProcessMonitor
from alerts.alert_manager import AlertManager

class TestFileMonitor(unittest.TestCase):
    def setUp(self):
        self.alert_manager = Mock()
        self.handler = FileIntegrityHandler(self.alert_manager)
        
    def test_is_critical_file(self):
        """Test critical file detection"""
        self.assertTrue(self.handler.is_critical_file("test.exe"))
        self.assertTrue(self.handler.is_critical_file("system.dll"))
        self.assertFalse(self.handler.is_critical_file("document.txt"))
        
    @patch('builtins.open', unittest.mock.mock_open(read_data=b'test data'))
    def test_calculate_hash(self):
        """Test file hash calculation"""
        hash_value = self.handler.calculate_hash("test.exe")
        self.assertIsNotNone(hash_value)
        self.assertEqual(len(hash_value), 64)  # SHA256 length

class TestProcessMonitor(unittest.TestCase):
    def setUp(self):
        self.alert_manager = Mock()
        self.monitor = ProcessMonitor(self.alert_manager)
        
    @patch('psutil.process_iter')
    def test_scan_processes(self):
        """Test process scanning"""
        mock_proc = Mock()
        mock_proc.pid = 1234
        mock_proc.name.return_value = "test.exe"
        mock_proc.cpu_percent.return_value = 50.0
        mock_proc.memory_info.return_value.rss = 1024 * 1024 * 100  # 100MB
        
        with patch('psutil.process_iter', return_value=[mock_proc]):
            self.monitor.scan_processes()
            
        # Should not trigger alerts for normal process
        self.alert_manager.create_alert.assert_not_called()

if __name__ == '__main__':
    unittest.main()