from pyrevit import DB


class RejectFailures(DB.IFailuresPreprocessor):
    def __init__(self, log):
        self.log = log

    def PreprocessFailures(self, accessor):
        messages = list(accessor.GetFailureMessages())
        for message in messages:
            self.log['warnings'].append(message.GetDescriptionText())
        if messages:
            return DB.FailureProcessingResult.ProceedWithRollBack
        return DB.FailureProcessingResult.Continue


def atomic(doc, title, log, action):
    status = DB.TransactionStatus
    tx = DB.Transaction(doc, title)
    handler = RejectFailures(log)
    try:
        if tx.Start() != status.Started:
            raise RuntimeError('Cannot start transaction')
        log['transaction'] = 'STARTED'
        options = tx.GetFailureHandlingOptions()
        options.SetFailuresPreprocessor(handler)
        options.SetClearAfterRollback(True)
        options.SetForcedModalHandling(True)
        tx.SetFailureHandlingOptions(options)
        action()
        outcome = tx.Commit()
        if outcome != status.Committed:
            log['transaction'] = str(outcome)
            raise RuntimeError('Commit failed. Review transaction and warnings.')
        log['transaction'] = 'COMMITTED'
    except Exception:
        if tx.GetStatus() == status.Started:
            if tx.RollBack() != status.RolledBack:
                raise RuntimeError('Rollback unconfirmed. Discard the test document.')
            log['transaction'] = 'ROLLED_BACK'
        raise
    finally:
        tx.Dispose()
