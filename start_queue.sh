#!/bin/bash
# Start the build queue ON THE CLUSTER (your Mac can be closed afterwards).
#   ./start_queue.sh queue-main 5 job-rw-jet-*.yaml job-rw-big-r4-*.yaml ...
# Watch:  kubectl -n <your-namespace> logs -f job/queue-main
# Stop:   kubectl -n <your-namespace> delete job queue-main   (running builds keep running)
set -e
QN=$1; N=$2; shift 2
[ -n "$QN" ] && [ -n "$N" ] && [ $# -gt 0 ] || { echo "usage: $0 QUEUE_NAME N job-files..."; exit 1; }
kubectl apply -f queue-rbac.yaml
kubectl -n <your-namespace> delete job "$QN" --ignore-not-found
kubectl -n <your-namespace> delete configmap "$QN-jobs" --ignore-not-found
args=(); order=""
for f in "$@"; do args+=(--from-file="$f"); order="$order $(basename "$f")"; done
kubectl -n <your-namespace> create configmap "$QN-jobs" "${args[@]}"
sed -e "s|__QN__|$QN|g" -e "s|__N__|$N|g" -e "s|__ORDER__|$order|g" job-queue-TEMPLATE.yaml | kubectl apply -f -
echo "queue $QN started with N=$N and $# job files"
