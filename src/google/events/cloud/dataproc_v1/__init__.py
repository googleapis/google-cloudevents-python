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
from google.events.cloud.dataproc_v1 import gapic_version as package_version


__version__ = package_version.__version__

# PEP 0810: Explicit Lazy Imports
# Python 3.15+ natively intercepts and defers these imports.
# Developers can disable this behavior and force eager imports.
# For more information, see:
# https://docs.python.org/3.15/library/sys.html#sys.set_lazy_imports_filter
# Older Python versions safely ignore this variable.
__lazy_modules__ = {
"google.events.cloud.dataproc_v1.types.data",
}



from .types.data import Attachment
from .types.data import AttachmentEventPayload
from .types.data import ExecutionTarget
from .types.data import ExecutionTargetEventPayload
from .types.data import KubernetesAttachment
from .types.data import KubernetesAttachmentEventPayload
from .types.data import KubernetesJob
from .types.data import KubernetesJobEventPayload
from .types.data import VirtualCluster
from .types.data import VirtualClusterEventPayload

__all__ = (
'Attachment',
'AttachmentEventPayload',
'ExecutionTarget',
'ExecutionTargetEventPayload',
'KubernetesAttachment',
'KubernetesAttachmentEventPayload',
'KubernetesJob',
'KubernetesJobEventPayload',
'VirtualCluster',
'VirtualClusterEventPayload',
)

