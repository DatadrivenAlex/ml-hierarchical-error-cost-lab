import unittest

from lab import *


class LabTests(unittest.TestCase):
    def test_cases(self):
        def case(name, check):
            with self.subTest(name=name):
                self.assertTrue(check())

        def error(kind, operation):
            with self.subTest(operation=operation.__code__.co_firstlineno):
                with self.assertRaises(kind):
                    operation()

        case('siblings', lambda: taxonomy_report({'r':None,'a':'r','b':'r'}, [('a','b')])['distance_counts'] == {2:1})
        case('ancestor', lambda: taxonomy_report({'r':None,'a':'r'}, [('a','r'),('a','a')])['mean_distance'] == .5)
        case('empty', lambda: taxonomy_report({'r':None},[])['accuracy'] is None)
        error(ValueError, lambda: taxonomy_report({'r':None,'a':'b','b':'a'}, []))
        error(ValueError, lambda: taxonomy_report({'r':None}, [('missing','r')]))
