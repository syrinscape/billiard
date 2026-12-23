import logging
import pickle
import sys
import unittest

from billiard.einfo import ExceptionInfo, Traceback


def fail():
    raise ValueError("worker failure")


def nested():
    fail()


class TracebackTests(unittest.TestCase):
    def test_log_pickled_exception(self):
        try:
            fail()
        except ValueError:
            info = pickle.loads(pickle.dumps(ExceptionInfo()))

        message = logging.Formatter().formatException(info.exc_info)
        self.assertIn("in fail", message)
        self.assertIn("ValueError: worker failure", message)
        self.assertIn("line %s," % info.tb.tb_next.tb_lineno, message)

    def test_log_truncated_traceback(self):
        try:
            nested()
        except ValueError:
            kind, exc, tb = sys.exc_info()
            trace = Traceback(tb, max_frames=0)

        message = logging.Formatter().formatException((kind, exc, trace))
        self.assertIn("[rest of traceback truncated]", message)
        self.assertIn("ValueError: worker failure", message)
