#!/bin/bash

IMAGE="victorpinzon/hello-knative:v1"

docker build -t $IMAGE .
docker push $IMAGE