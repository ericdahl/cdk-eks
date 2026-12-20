#!/usr/bin/env python3

from aws_cdk import App

from eks.cdk_eks_stack import CdkEksStack


app = App()
CdkEksStack(app, "cdk-eks")

app.synth()
