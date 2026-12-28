import inspect
import pytest

from swarmauri_core.executions import IExecutionController, IExecutionDriver
from swarmauri_core.tasks import ITaskManager, ITaskStore
from swarmauri_core.permissions import IPermissionPolicy, IPermission
from swarmauri_core.delegation import IDelegationService, IGrantStore
from swarmauri_core.invocations import IInvoker, IAuthorityStrategy
from swarmauri_core.workflows import (
    IGraphDefinition,
    IEdgeDefinition,
    INodeDefinition,
)

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "contract",
    [
        IExecutionController,
        IExecutionDriver,
        ITaskManager,
        ITaskStore,
        IPermissionPolicy,
        IPermission,
        IDelegationService,
        IGrantStore,
        IGraphDefinition,
        IEdgeDefinition,
        INodeDefinition,
        IInvoker,
        IAuthorityStrategy,
    ],
)
def test_contracts_require_implementations(contract):
    assert inspect.isabstract(contract)
    with pytest.raises(TypeError):
        contract()
