#!/bin/bash
# ─────────────────────────────────────────────────────────────────────────────
# Blue-Green Traffic Switch Script
# Usage:
#   ./switch-traffic.sh blue   → Switch traffic to Blue (v1)
#   ./switch-traffic.sh green  → Switch traffic to Green (v2)
#   ./switch-traffic.sh status → Show current active environment
# ─────────────────────────────────────────────────────────────────────────────

set -e    # Exit immediately if any command fails

SERVICE_NAME="securebank-service"

# ── Helper: Get current environment ──────────────────────────────────────────
get_current_env() {
    kubectl get service $SERVICE_NAME \
        -o jsonpath='{.spec.selector.environment}' 2>/dev/null || echo "unknown"
}

# ── Helper: Wait for pods to be ready ────────────────────────────────────────
wait_for_pods() {
    local env=$1
    echo "⏳ Waiting for $env pods to be ready..."
    kubectl wait deployment/${env}-deployment \
        --for=condition=available \
        --timeout=120s
    echo "✅ All $env pods are ready!"
}

# ── Helper: Run health check ──────────────────────────────────────────────────
health_check() {
    local url=$1
    local max_retries=5
    local retry=0

    echo "🔍 Running health checks..."
    while [ $retry -lt $max_retries ]; do
        status=$(curl -s -o /dev/null -w "%{http_code}" $url/health)
        if [ "$status" = "200" ]; then
            echo "✅ Health check passed (HTTP $status)"
            return 0
        fi
        retry=$((retry + 1))
        echo "  Attempt $retry/$max_retries failed (HTTP $status). Retrying..."
        sleep 3
    done

    echo "❌ Health checks failed after $max_retries attempts!"
    return 1
}

# ── Main Logic ────────────────────────────────────────────────────────────────
TARGET=$1
CURRENT=$(get_current_env)

case $TARGET in

    blue)
        echo "🔵 Switching traffic to BLUE environment (v1)..."
        echo "   Current: $CURRENT"

        wait_for_pods "blue"

        #BLUE_URL=$(minikube service blue-service --url 2>/dev/null)
        #health_check $BLUE_URL

        kubectl patch service $SERVICE_NAME \
            -p '{"spec":{"selector":{"environment":"blue"}}}'

        echo ""
        echo "✅ SUCCESS: Traffic is now flowing to BLUE (v1)"
        echo "   Verify: curl $(minikube service $SERVICE_NAME --url)/"
        ;;

    green)
        echo "🟢 Switching traffic to GREEN environment (v2)..."
        echo "   Current: $CURRENT"

        wait_for_pods "green"

        #GREEN_URL=$(minikube service green-service --url 2>/dev/null)
        #health_check $GREEN_URL

        kubectl patch service $SERVICE_NAME \
            -p '{"spec":{"selector":{"environment":"green"}}}'

        echo ""
        echo "✅ SUCCESS: Traffic is now flowing to GREEN (v2)"
        echo "   Verify: curl $(minikube service $SERVICE_NAME --url)/"
        ;;

    status)
        CURRENT=$(get_current_env)
        echo "📊 Current Active Environment: $CURRENT"
        echo ""
        echo "📦 Pod Status:"
        kubectl get pods -l app=securebank \
            --no-headers \
            -o custom-columns=\
'NAME:.metadata.name,ENV:.metadata.labels.environment,STATUS:.status.phase'
        echo ""
        echo "🔗 Service:"
        kubectl get service $SERVICE_NAME
        ;;

    *)
        echo "❌ Usage: $0 {blue|green|status}"
        echo ""
        echo "  blue   → Switch traffic to Blue (v1)"
        echo "  green  → Switch traffic to Green (v2)"
        echo "  status → Show current active environment"
        exit 1
        ;;
esac