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
from __future__ import annotations

from typing import MutableMapping, MutableSequence

import proto  # type: ignore

import google.protobuf.timestamp_pb2 as timestamp_pb2  # type: ignore
import google.rpc.status_pb2 as status_pb2  # type: ignore


__protobuf__ = proto.module(
    package='google.events.cloud.dataproc.v1',
    manifest={
        'Attachment',
        'VirtualCluster',
        'KubernetesJob',
        'KubernetesAttachment',
        'ExecutionTarget',
        'AttachmentEventPayload',
        'VirtualClusterEventPayload',
        'KubernetesJobEventPayload',
        'KubernetesAttachmentEventPayload',
        'ExecutionTargetEventPayload',
    },
)


class Attachment(proto.Message):
    r"""Message describing Attachment object.

    Attributes:
        name (str):
            The resource name of the attachment, in the format:
            ``projects/{project}/locations/{location}/attachments/{attachment}``
        uid (str):
            The unique identifier for the attachment.
        create_time (google.protobuf.timestamp_pb2.Timestamp):
            The time when the attachment was created.
        update_time (google.protobuf.timestamp_pb2.Timestamp):
            The time when the attachment was last
            updated.
        labels (MutableMapping[str, str]):
            Labels as key value pairs.
        gke_cluster (str):
            The GKE cluster resource name. Format:
            ``projects/{project}/locations/{location}/clusters/{cluster}``
        state (str):
            The current state of the attachment.
            Example values: CREATING, FAILED, ACTIVE,
            DELETING.
        error_details (google.rpc.status_pb2.Status):
            Error details if the attachment is in a
            FAILED state.
    """

    name: str = proto.Field(
        proto.STRING,
        number=1,
    )
    uid: str = proto.Field(
        proto.STRING,
        number=2,
    )
    create_time: timestamp_pb2.Timestamp = proto.Field(
        proto.MESSAGE,
        number=3,
        message=timestamp_pb2.Timestamp,
    )
    update_time: timestamp_pb2.Timestamp = proto.Field(
        proto.MESSAGE,
        number=4,
        message=timestamp_pb2.Timestamp,
    )
    labels: MutableMapping[str, str] = proto.MapField(
        proto.STRING,
        proto.STRING,
        number=5,
    )
    gke_cluster: str = proto.Field(
        proto.STRING,
        number=6,
    )
    state: str = proto.Field(
        proto.STRING,
        number=7,
    )
    error_details: status_pb2.Status = proto.Field(
        proto.MESSAGE,
        number=8,
        message=status_pb2.Status,
    )


class VirtualCluster(proto.Message):
    r"""Message describing VirtualCluster object.

    Attributes:
        name (str):
            The resource name of the virtual cluster, in the format:
            ``projects/{project}/locations/{location}/attachments/{attachment}/virtualClusters/{virtual_cluster}``
        uid (str):
            The unique identifier for the virtual
            cluster.
        create_time (google.protobuf.timestamp_pb2.Timestamp):
            The time when the virtual cluster was
            created.
        update_time (google.protobuf.timestamp_pb2.Timestamp):
            The time when the virtual cluster was last
            updated.
        labels (MutableMapping[str, str]):
            User-provided labels for the virtual cluster.
        kubernetes_namespace (str):
            Target Kubernetes namespace on the attached
            GKE cluster.
        state (str):
            Current operational state of the Virtual
            Cluster. Example values: CREATING, FAILED,
            ACTIVE, DELETING.
        error_details (google.rpc.status_pb2.Status):
            Error details populated if state is FAILED.
    """

    name: str = proto.Field(
        proto.STRING,
        number=1,
    )
    uid: str = proto.Field(
        proto.STRING,
        number=2,
    )
    create_time: timestamp_pb2.Timestamp = proto.Field(
        proto.MESSAGE,
        number=3,
        message=timestamp_pb2.Timestamp,
    )
    update_time: timestamp_pb2.Timestamp = proto.Field(
        proto.MESSAGE,
        number=4,
        message=timestamp_pb2.Timestamp,
    )
    labels: MutableMapping[str, str] = proto.MapField(
        proto.STRING,
        proto.STRING,
        number=5,
    )
    kubernetes_namespace: str = proto.Field(
        proto.STRING,
        number=6,
    )
    state: str = proto.Field(
        proto.STRING,
        number=7,
    )
    error_details: status_pb2.Status = proto.Field(
        proto.MESSAGE,
        number=8,
        message=status_pb2.Status,
    )


class KubernetesJob(proto.Message):
    r"""Message describing KubernetesJob object.

    Attributes:
        name (str):
            The resource name of the kubernetes job, in the format:
            ``projects/{project}/locations/{location}/kubernetesJobs/{kubernetes_job}``
        virtual_cluster (str):
            The virtual cluster. Format:
            ``projects/{project}/locations/{location}/attachments/{attachment}/virtualClusters/{virtual_cluster}``
        labels (MutableMapping[str, str]):
            The labels to associate with this job.
        state (str):
            The state of the job.
            Example values: PENDING, CREATING, RUNNING,
            FAILED, SUCCEEDED, CANCELING, CANCELLED.
        error_details (google.rpc.status_pb2.Status):
            Error details.
        create_time (google.protobuf.timestamp_pb2.Timestamp):
            Create time stamp.
        update_time (google.protobuf.timestamp_pb2.Timestamp):
            Update time stamp.
    """

    name: str = proto.Field(
        proto.STRING,
        number=1,
    )
    virtual_cluster: str = proto.Field(
        proto.STRING,
        number=2,
    )
    labels: MutableMapping[str, str] = proto.MapField(
        proto.STRING,
        proto.STRING,
        number=3,
    )
    state: str = proto.Field(
        proto.STRING,
        number=4,
    )
    error_details: status_pb2.Status = proto.Field(
        proto.MESSAGE,
        number=5,
        message=status_pb2.Status,
    )
    create_time: timestamp_pb2.Timestamp = proto.Field(
        proto.MESSAGE,
        number=6,
        message=timestamp_pb2.Timestamp,
    )
    update_time: timestamp_pb2.Timestamp = proto.Field(
        proto.MESSAGE,
        number=7,
        message=timestamp_pb2.Timestamp,
    )


class KubernetesAttachment(proto.Message):
    r"""Message describing a KubernetesAttachment object.

    Attributes:
        name (str):
            The resource name of the KubernetesAttachment, in the
            format:
            ``projects/{project}/locations/{location}/kubernetesAttachments/{kubernetes_attachment}``
        uid (str):
            The unique identifier for the
            KubernetesAttachment.
        create_time (google.protobuf.timestamp_pb2.Timestamp):
            The time when the KubernetesAttachment was
            created.
        update_time (google.protobuf.timestamp_pb2.Timestamp):
            The time when the KubernetesAttachment was
            last updated.
        labels (MutableMapping[str, str]):
            Labels as key value pairs.
        gke_cluster (str):
            The GKE cluster resource name. Format:
            ``projects/{project}/locations/{location}/clusters/{cluster}``
        state (str):
            The current state of the
            KubernetesAttachment. Example values: CREATING,
            ACTIVE, UPDATING, DELETING, FAILED.
        error_details (google.rpc.status_pb2.Status):
            Error details if the KubernetesAttachment is
            in a FAILED state.
    """

    name: str = proto.Field(
        proto.STRING,
        number=1,
    )
    uid: str = proto.Field(
        proto.STRING,
        number=2,
    )
    create_time: timestamp_pb2.Timestamp = proto.Field(
        proto.MESSAGE,
        number=3,
        message=timestamp_pb2.Timestamp,
    )
    update_time: timestamp_pb2.Timestamp = proto.Field(
        proto.MESSAGE,
        number=4,
        message=timestamp_pb2.Timestamp,
    )
    labels: MutableMapping[str, str] = proto.MapField(
        proto.STRING,
        proto.STRING,
        number=5,
    )
    gke_cluster: str = proto.Field(
        proto.STRING,
        number=6,
    )
    state: str = proto.Field(
        proto.STRING,
        number=7,
    )
    error_details: status_pb2.Status = proto.Field(
        proto.MESSAGE,
        number=8,
        message=status_pb2.Status,
    )


class ExecutionTarget(proto.Message):
    r"""Message describing an ExecutionTarget object.

    Attributes:
        name (str):
            The resource name of the ExecutionTarget, in the format:
            ``projects/{project}/locations/{location}/kubernetesAttachments/{kubernetes_attachment}/executionTargets/{execution_target}``
        uid (str):
            The unique identifier for the
            ExecutionTarget.
        create_time (google.protobuf.timestamp_pb2.Timestamp):
            The time when the ExecutionTarget was
            created.
        update_time (google.protobuf.timestamp_pb2.Timestamp):
            The time when the ExecutionTarget was last
            updated.
        labels (MutableMapping[str, str]):
            User-provided labels for the ExecutionTarget.
        kubernetes_namespace (str):
            Target Kubernetes namespace on the attached
            GKE cluster.
        state (str):
            Current operational state of the
            ExecutionTarget. Example values: CREATING,
            ACTIVE, UPDATING, DELETING, FAILED.
        error_details (google.rpc.status_pb2.Status):
            Error details populated if state is FAILED.
    """

    name: str = proto.Field(
        proto.STRING,
        number=1,
    )
    uid: str = proto.Field(
        proto.STRING,
        number=2,
    )
    create_time: timestamp_pb2.Timestamp = proto.Field(
        proto.MESSAGE,
        number=3,
        message=timestamp_pb2.Timestamp,
    )
    update_time: timestamp_pb2.Timestamp = proto.Field(
        proto.MESSAGE,
        number=4,
        message=timestamp_pb2.Timestamp,
    )
    labels: MutableMapping[str, str] = proto.MapField(
        proto.STRING,
        proto.STRING,
        number=5,
    )
    kubernetes_namespace: str = proto.Field(
        proto.STRING,
        number=6,
    )
    state: str = proto.Field(
        proto.STRING,
        number=7,
    )
    error_details: status_pb2.Status = proto.Field(
        proto.MESSAGE,
        number=8,
        message=status_pb2.Status,
    )


class AttachmentEventPayload(proto.Message):
    r"""The data within all Dataproc MSG Attachment state changed
    events.

    Attributes:
        attachment (google.events.cloud.dataproc_v1.types.Attachment):
            The Attachment event payload.
    """

    attachment: 'Attachment' = proto.Field(
        proto.MESSAGE,
        number=1,
        message='Attachment',
    )


class VirtualClusterEventPayload(proto.Message):
    r"""The data within all Dataproc MSG VirtualCluster state changed
    events.

    Attributes:
        virtual_cluster (google.events.cloud.dataproc_v1.types.VirtualCluster):
            The VirtualCluster event payload.
    """

    virtual_cluster: 'VirtualCluster' = proto.Field(
        proto.MESSAGE,
        number=1,
        message='VirtualCluster',
    )


class KubernetesJobEventPayload(proto.Message):
    r"""The data within all Dataproc MSG KubernetesJob state changed
    events.

    Attributes:
        kubernetes_job (google.events.cloud.dataproc_v1.types.KubernetesJob):
            The KubernetesJob event payload.
    """

    kubernetes_job: 'KubernetesJob' = proto.Field(
        proto.MESSAGE,
        number=1,
        message='KubernetesJob',
    )


class KubernetesAttachmentEventPayload(proto.Message):
    r"""The data within all Dataproc KubernetesAttachment state
    changed events.

    Attributes:
        kubernetes_attachment (google.events.cloud.dataproc_v1.types.KubernetesAttachment):
            The KubernetesAttachment event payload.
    """

    kubernetes_attachment: 'KubernetesAttachment' = proto.Field(
        proto.MESSAGE,
        number=1,
        message='KubernetesAttachment',
    )


class ExecutionTargetEventPayload(proto.Message):
    r"""The data within all Dataproc ExecutionTarget state changed
    events.

    Attributes:
        execution_target (google.events.cloud.dataproc_v1.types.ExecutionTarget):
            The ExecutionTarget event payload.
    """

    execution_target: 'ExecutionTarget' = proto.Field(
        proto.MESSAGE,
        number=1,
        message='ExecutionTarget',
    )


__all__ = tuple(sorted(__protobuf__.manifest))
