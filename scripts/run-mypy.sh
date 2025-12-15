#!/bin/bash
# Wrapper script for mypy that uses uv
exec uv run mypy "$@"

