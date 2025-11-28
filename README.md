# 🚀 Demo Serverless con Knative en Kubernetes (EKS)

Este proyecto demuestra cómo ejecutar una aplicación **serverless** en Kubernetes utilizando **Knative**, **Kourier** y **FastAPI**, incluyendo autoscaling por concurrencia y scale-to-zero.

---

## 📁 Estructura del Proyecto

├── cluster.yaml # Configuración del cluster EKS (eksctl)
├── app/
│ ├── src/main.py # Aplicación FastAPI
│ ├── requirements.txt
│ └── Dockerfile
└── k8s/knative-service.yaml # Knative Service (autoscaling & scale-to-zero)


---

## 🏗️ 1. Crear el cluster EKS

```bash
eksctl create cluster -f cluster.yaml
```

## 🏗️ 2. Instalar Knative + Kourier
```bash
kubectl apply -f https://github.com/knative/serving/releases/latest/download/serving-crds.yaml
kubectl apply -f https://github.com/knative/serving/releases/latest/download/serving-core.yaml
kubectl apply -f https://github.com/knative/net-kourier/releases/latest/download/kourier.yaml
```
## 🏗️ 3. Configurar Knative para usar Kourier
```bash
kubectl patch configmap/config-network \
  -n knative-serving \
  --type merge \
  -p '{"data":{"ingress.class":"kourier.ingress.networking.knative.dev"}}'
```

## 🏗️ 4. Configurar dominio externo con sslip.io

Obtener IP del Loadbalancer
```bash
kubectl -n kourier-system get svc kourier -o jsonpath='{.status.loadBalancer.ingress[0].ip}'
```

Ejemplo de dominio dinámico
```bash
54-165-102-141.sslip.io
```

Aplicarlo
```bash
kubectl patch configmap config-domain \
  -n knative-serving \
  --type merge \
  -p '{"data":{"54-165-102-141.sslip.io":""}}'

```

## 🏗️ 5. Construir y publicar la imagen
```bash
docker build -t <usuario>/hello-knative .
docker push <usuario>/hello-knative
```

## 🏗️ 6. Desplegar el servicio con Knative
```bash
kubectl apply -f k8s/knative-service.yaml
kubectl get ksvc hello-knative
```

Obtener URL pública
```bash
kubectl get ksvc hello-knative -o jsonpath='{.status.url}'
```

## 🏗️ 7. Probar autoscaling y scale to zero
Ver pods en tiempo real
```bash
kubectl get pods -w
```

Enviar carga concurrente:
```bash
URL=http://hello-knative.default.<ip>.sslip.io
seq 1 200 | xargs -n1 -P20 -I{} curl -s $URL > /dev/null
```