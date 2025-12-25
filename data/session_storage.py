class SessionStorage:
    def __init__(self):
        self._sessions: dict[int, dict] = {}
        self._callbacks = {}

    def _init_if_not_exists(self, user_id: int):
        self._sessions.setdefault(user_id, {'loads': False})

    def save(self, key: str, data: dict):
        self._callbacks[key] = data

    def pop(self, key: str) -> dict | None:
        return self._callbacks.pop(key, None)

    def start_loading(self, user_id: int):
        self._init_if_not_exists(user_id)
        self._sessions[user_id]['loads'] = True

    def end_loading(self, user_id: int):
        self._init_if_not_exists(user_id)
        self._sessions[user_id]['loads'] = False

    def is_loading(self, user_id: int) -> bool:
        return self._sessions.get(user_id, {}).get('loads', False)


session_storage = SessionStorage()
