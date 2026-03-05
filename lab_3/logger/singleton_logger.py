import threading


class LoggerSingleton:
    _instance = None
    _lock = threading.Lock()

    def __init__(self):
        if hasattr(self, "_initialized"):
            return
        self.file = open("lab_3/results.txt", "a", encoding="utf-8")
        self._initialized = True

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance

    def log(self, msg):
        self.file.write(msg + "\n")
        self.file.flush()
