class BaseCheck:
    id = ""
    name = ""
    severity = ""
    score = 0

    def run(self, ssh_client):
        raise NotImplementedError

