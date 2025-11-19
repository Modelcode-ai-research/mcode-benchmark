# MoCode Benchmark

Evaluation benchmark for API translation across programming languages and frameworks.

## Structure

```
.
├── benchmark-skeleton/    # Template for new benchmarks
├── dataset/               # Benchmark instances
│   └── hello-translation/ # Python → Java simple API
├── scripts/
│   └── init_benchmark.py  # Create new benchmark from template
└── BENCHMARK_GUIDE.md     # Detailed guide for creating benchmarks
```

## Quick Start

**Create a new benchmark:**
```bash
python3 scripts/init_benchmark.py \
  --name "your-benchmark-name" \
  --source python \
  --target go \
  --description "Brief description" \
  --source-desc "Flask-based" \
  --target-desc "Gin-based" \
  --source-build "pip install -r requirements.txt" \
  --source-run "python app.py" \
  --source-port-env "PORT" \
  --target-build "go build -o app" \
  --target-run "./app" \
  --target-port-env "SERVER_PORT"
```

**Run tests on a benchmark:**
```bash
cd dataset/hello-translation
./test.sh
```

See [BENCHMARK_GUIDE.md](BENCHMARK_GUIDE.md) for detailed instructions.
