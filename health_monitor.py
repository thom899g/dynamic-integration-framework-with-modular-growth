import psutil
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class HealthMonitor:
    """
    Monitors system health and resources, providing status updates for informed decision-making.
    
    Attributes:
        cpu_usage_threshold (float): Percentage above which CPU is considered stressed.
        memory_usage_threshold (float): Percentage above which memory is considered low.
        disk_space_threshold (int): Minimum available disk space in MB.
        network_latency_threshold (float): Maximum acceptable network latency in seconds.
    """
    
    def __init__(self, cpu_threshold=80.0, memory_threshold=70.0, 
                 disk_threshold=500, network_threshold=1.0):
        self.cpu_usage_threshold = cpu_threshold
        self.memory_usage_threshold = memory_threshold
        self.disk_space_threshold = disk_threshold * 1024 * 1024  # Convert to bytes
        self.network_latency_threshold = network_threshold
        
    def check_cpu_usage(self):
        """Checks CPU usage and returns status."""
        try:
            cpu_percent = psutil.cpu_percent(interval=1)
            status = {
                'timestamp': datetime.now().isoformat(),
                'metric': 'cpu_usage',
                'value': cpu_percent,
                'status': 'normal' if cpu_percent < self.cpu_usage_threshold else 'high'
            }
            logger.info(f"CPU Usage: {cpu_percent}%")
            return status
        except Exception as e:
            logger.error(f"Failed to get CPU usage: {e}")
            return {'error': str(e)}
    
    def check_memory_usage(self):
        """Checks memory usage and returns status."""
        try:
            mem = psutil.virtual_memory()
            memory_percent = mem.percent
            status = {
                'timestamp': datetime.now().isoformat(),
                'metric': 'memory_usage',
                'value': memory_percent,
                'status': 'normal' if memory_percent < self.memory_usage_threshold else 'low'
            }
            logger.info(f"Memory Usage: {memory_percent}%")
            return status
        except Exception as e:
            logger.error(f"Failed to get Memory usage: {e}")
            return {'error': str(e)}
    
    def check_disk_space(self):
        """Checks disk space and returns status."""
        try:
            disk = psutil.disk_usage('/')
            free = disk.free / 1024**3  # Convert to GB
            status = {
                'timestamp': datetime.now().isoformat(),
                'metric': 'disk_space',
                'value': free,
                'status': 'normal' if free > self.disk_space_threshold else 'low'
            }
            logger.info(f"Free Disk Space: {free:.2f} GB")
            return status
        except Exception as e:
            logger.error(f"Failed to get Disk space: {e}")
            return {'error': str(e)}
    
    def check_network_latency(self):
        """Checks network latency and returns status."""
        try:
            # Simplified check; real implementation might use ping or other tools
            latency = psutil.net_if_stats().get('eth0', {}).get('duplex', 1.0)
            status = {
                'timestamp': datetime.now().isoformat(),
                'metric': 'network_latency',
                'value': latency,
                'status': 'normal' if latency < self.network_latency_threshold else 'high'
            }
            logger.info(f"Network Latency: {latency} s")
            return status
        except Exception as e:
            logger.error(f"Failed to get Network latency: {e}")
            return {'error': str(e)}
    
    def check_integration_points(self):
        """Checks active integration points and returns status."""
        try:
            # This is a placeholder; actual implementation would query live integrations
            active_integrations = 5  # Example number
            status = {
                'timestamp': datetime.now().isoformat(),
                'metric': 'integration_points',
                'value': active_integrations,
                'status': 'normal' if active_integrations < 10 else 'high'
            }
            logger.info(f"Active Integrations: {active_integrations}")
            return status
        except Exception as e:
            logger.error(f"Failed to get Integration points: {e}")
            return {'error': str(e)}
    
    def check_error_states(self):
        """Checks for system errors and returns status."""
        try:
            # This is a placeholder; actual implementation would monitor error logs or states
            has_errors = False  # Example state
            status = {
                'timestamp': datetime.now().isoformat(),
                'metric': 'error_state',
                'value': 1 if has_errors else 0,
                'status': 'normal' if not has_errors else 'error'
            }
            logger.info("System Errors: Normal" if not has_errors else "Error detected")
            return status
        except Exception as e:
            logger.error(f"Failed to check Error states: {e}")
            return {'error': str(e)}
    
    def get_system_health(self):
        """Comprehensive system health check."""
        health = {}
        try:
            # Run all checks in parallel for efficiency
            import concurrent.futures
            
            with concurrent.futures.ThreadPoolExecutor() as executor:
                futures = {
                    'cpu_usage': executor.submit(self.check_cpu_usage),
                    'memory_usage': executor.submit(self.check_memory_usage),
                    'disk_space': executor.submit(self.check_disk_space),
                    'network_latency': executor.submit(self.check_network_latency),
                    'integration_points': executor.submit(self.check_integration_points),
                    'error_states': executor.submit(self.check_error_states)
                }
                
            for metric,