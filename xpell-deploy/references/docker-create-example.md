# Synthetic Docker create rehearsal

Use a disposable local Docker daemon and an already loaded Node image. Set `IMAGE_ID` to the verified immutable local image ID and `PLATFORM` to its verified platform. The fixture uses an isolated namespace, a loopback HTTP response and disposable containers. It runs without mounts, host port publication, or provider calls.

```sh
set -eu
: "${IMAGE_ID:?Set the verified local Node image ID}"
: "${PLATFORM:?Set the verified image platform, such as linux/amd64}"
case "$IMAGE_ID" in
  sha256:*) ;;
  *) printf '%s\n' 'Use an immutable image ID.' >&2; exit 1 ;;
esac
test "$(docker image inspect --format '{{.Id}}' "$IMAGE_ID")" = "$IMAGE_ID"
test "$(docker image inspect --format '{{.Os}}/{{.Architecture}}' "$IMAGE_ID")" = "$PLATFORM"

scratch=$(mktemp -d)
prefix="xpell-deploy-$(basename "$scratch" | tr '[:upper:]' '[:lower:]')"
proxy="$prefix-proxy"
app="$prefix-app"
bad="$prefix-rejected"
cleanup() {
  docker rm -f "$app" "$bad" "$proxy" >/dev/null 2>&1 || true
  rm -f "$scratch/rejected.log"
  rmdir "$scratch"
}
trap cleanup EXIT

docker run -d --pull=never --platform "$PLATFORM" --network none \
  --name "$proxy" --entrypoint node "$IMAGE_ID" -e 'setTimeout(()=>{},120000)' >/dev/null

if docker create --pull=never --platform "$PLATFORM" --network "container:$proxy" \
  --hostname inherited-name --name "$bad" "$IMAGE_ID" --version >"$scratch/rejected.log" 2>&1; then
  printf '%s\n' 'Expected create to reject the conflicting hostname.' >&2
  exit 1
fi
grep -i 'conflicting options: hostname.*network mode' "$scratch/rejected.log"

docker create --pull=never --platform "$PLATFORM" --network "container:$proxy" \
  --name "$app" --entrypoint node "$IMAGE_ID" -e \
  'require("node:http").createServer((_,res)=>res.end("ready")).listen(18321,"127.0.0.1")' >/dev/null
test "$(docker inspect --format '{{.State.Status}}' "$app")" = created
docker start "$app" >/dev/null

test "$(docker exec "$proxy" hostname)" = "$(docker exec "$app" hostname)"
test "$(docker exec "$proxy" readlink /proc/self/ns/net)" = "$(docker exec "$app" readlink /proc/self/ns/net)"
docker exec "$proxy" node -e '
  (async () => {
    for (let attempt = 0; attempt < 20; attempt++) {
      try {
        const response = await fetch("http://127.0.0.1:18321", {signal: AbortSignal.timeout(300)});
        if (response.ok && (await response.text()) === "ready") return;
      } catch {}
      await new Promise(resolve => setTimeout(resolve, 250));
    }
    process.exitCode = 1;
  })()'
printf '%s\n' 'PASS: stopped create, inherited identity, and shared-namespace readiness'
```

This verifies the Docker namespace behavior. A release rehearsal applies the same comparison to the application's actual image and supported create spec, then checks the application's own storage, access, and rollback contract.
