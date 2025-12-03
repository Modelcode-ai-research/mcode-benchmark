# ISS-006: Consider sharing pre-built Docker images

**Status:** Open
**Priority:** Low
**Benchmark:** All

## Description

Currently team members need to build Docker images locally from Dockerfiles. Consider pushing pre-built images to a registry (Docker Hub, AWS ECR, etc.) for faster setup.

## Benefits

- Faster onboarding for new team members
- No build time required
- Guaranteed identical environment

## Trade-offs

- Need to maintain registry access
- Large file sizes
- Need to rebuild and push when Dockerfile changes
