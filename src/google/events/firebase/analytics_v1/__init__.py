# -*- coding: utf-8 -*-
# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
from google.events.firebase.analytics_v1 import gapic_version as package_version


__version__ = package_version.__version__

# PEP 0810: Explicit Lazy Imports
# Python 3.15+ natively intercepts and defers these imports.
# Developers can disable this behavior and force eager imports.
# For more information, see:
# https://docs.python.org/3.15/library/sys.html#sys.set_lazy_imports_filter
# Older Python versions safely ignore this variable.
__lazy_modules__ = {
"google.events.firebase.analytics_v1.types.data",
}



from .types.data import AnalyticsLogData
from .types.data import AnalyticsValue
from .types.data import AppInfo
from .types.data import DeviceInfo
from .types.data import EventDimensions
from .types.data import ExportBundleInfo
from .types.data import GeoInfo
from .types.data import LtvInfo
from .types.data import TrafficSource
from .types.data import UserDimensions
from .types.data import UserPropertyValue

__all__ = (
'AnalyticsLogData',
'AnalyticsValue',
'AppInfo',
'DeviceInfo',
'EventDimensions',
'ExportBundleInfo',
'GeoInfo',
'LtvInfo',
'TrafficSource',
'UserDimensions',
'UserPropertyValue',
)

