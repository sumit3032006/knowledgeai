
import logging
import os

class LoggingService:
    @staticmethod
    def setup_logging():
        log_dir = "logs"
        os.makedirs(log_dir, exist_ok=True)
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(os.path.join(log_dir, "app.log")),
                logging.StreamHandler()
            ]
        )

    @staticmethod
    def log_request(user_id, method, path, status_code):
        logging.info(f"User: {user_id} | Method: {method} | Path: {path} | Status: {status_code}")
