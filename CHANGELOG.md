# Changelog

All notable changes to this project will be documented in this file.

## [0.1.0] - 2024-01-XX

### Added
- Initial release of smarttimer
- `Timer` class for context manager and decorator timing
- `time_block()` convenience function
- `benchmark()` decorator for function timing
- `measure()` function with repeat and warmup support
- `compare()` function for benchmarking multiple functions
- `TimingContext()` for silent timing capture
- `profile_memory()` decorator for memory usage tracking (requires psutil)
- Comprehensive test suite
- Full documentation and examples

### Features
- Zero dependencies for core functionality
- Optional memory profiling with psutil
- Configurable precision and output
- Enable/disable timing conditionally
- Statistical analysis for repeated measurements
- Clean, consistent output formatting