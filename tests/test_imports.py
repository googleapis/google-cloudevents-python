# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import importlib
import os
import unittest

import google.events


class TestPackageImports(unittest.TestCase):
    """Verify every generated module imports cleanly with only declared runtime deps."""

    def test_import_all_modules(self):
        modules = set()
        for root_path in google.events.__path__:
            for dirpath, _, filenames in os.walk(root_path):
                rel_dir = os.path.relpath(dirpath, root_path)
                parts = [] if rel_dir == "." else rel_dir.split(os.sep)
                if "__init__.py" in filenames and parts:
                    modules.add("google.events." + ".".join(parts))
                for filename in filenames:
                    if filename.endswith(".py") and filename != "__init__.py":
                        mod_name = filename[:-3]
                        modules.add("google.events." + ".".join(parts + [mod_name]))

        self.assertGreater(len(modules), 0)
        for name in sorted(modules):
            importlib.import_module(name)


if __name__ == "__main__":
    unittest.main()
