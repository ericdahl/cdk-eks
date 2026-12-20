from aws_cdk import Stack
import aws_cdk.aws_eks as eks
from aws_cdk.lambda_layer_kubectl_v37 import KubectlV37Layer
from constructs import Construct


class CdkEksStack(Stack):

    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        cluster = eks.Cluster(self, "cdk-eks",
                              version=eks.KubernetesVersion.V1_37,
                              kubectl_layer=KubectlV37Layer(self, "KubectlLayer"))

        cluster.add_manifest('hello', {
            "apiVersion": 'v1',
            "kind": 'Pod',
            "metadata": {
                "name": 'mypod'
            },
            "spec": {
                "containers": [
                    {
                        "name": 'hello',
                        "image": 'paulbouwer/hello-kubernetes:1.10',
                        "ports": [
                            {
                                "containerPort": 8080
                            }
                        ]
                    }
                ]
            }
        })

