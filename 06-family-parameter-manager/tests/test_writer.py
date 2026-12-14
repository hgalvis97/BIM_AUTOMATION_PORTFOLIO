import unittest
from p06.writer import modify, Stop


class Adapter:
    SharedParametersFilename = 'original'
    state = 'Uninitialized'
    fail = ''

    def __init__(self):
        self.app = self

    def transaction(self, doc):
        return self

    def Start(self):
        self.state = 'Started'
        return self.state

    def GetStatus(self):
        return self.state

    def add(self, doc):
        assert self.SharedParametersFilename == 'canonical'
        if self.fail in ('add','rollback'):
            raise RuntimeError()

    def Commit(self):
        if self.fail == 'commit':
            raise RuntimeError()
        self.state = self.fail if self.fail in ('Pending','RolledBack') else 'Committed'
        return self.state

    def RollBack(self):
        if self.fail == 'rollback':
            raise RuntimeError()
        self.state = 'RolledBack'
        return self.state


class Transaction(unittest.TestCase):
    def test_transaction(self):
        for fail in ('','add','commit','RolledBack','Pending','rollback'):
            a = Adapter()
            a.fail = fail
            log = {}
            args = (a,None,'canonical',[dict(operation='ADD')],log)
            if fail:
                error = Stop if fail in ('Pending','rollback') else (
                    ValueError if fail == 'RolledBack' else RuntimeError)
                with self.assertRaises(error):
                    modify(*args)
                if error != Stop:
                    self.assertEqual(log['transaction'],'RolledBack')
            else:
                modify(*args)
                self.assertEqual(log['transaction'],'Committed')
            self.assertEqual(a.SharedParametersFilename,'original')
