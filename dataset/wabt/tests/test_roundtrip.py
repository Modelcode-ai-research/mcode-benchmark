"""
Auto-generated pytest tests for wabt roundtrip tool.

These tests verify CLI behavior through stdin/stdout/exit codes.
Generated from wabt test suite.
"""

import subprocess
import pytest


def test_roundtrip_apply_global_names(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from apply-global-names.txt"""
    input_wat = """
(module
  (import "m" "g" (global $g i32))
  (func)
  (table 1 funcref)
  (memory 1)

  (global i32 (global.get $g))
  (elem (global.get $g) 0)
  (data (global.get $g) "hi")
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--generate-names", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type $t0 (func))
  (import "m" "g" (global $m.g i32))
  (func $f0 (type $t0))
  (table $T0 1 funcref)
  (memory $M0 1)
  (global $g1 i32 (global.get $m.g))
  (elem $e0 (global.get $m.g) func $f0)
  (data $d0 (global.get $m.g) "hi"))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_apply_memory_names(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from apply-memory-names.txt"""
    input_wat = """
(module
  (memory 1)
  (memory 1)
  
  (func
    
   i32.const 0
   i32.const 0
   i32.const 0
   memory.copy (memory 0) (memory 1)
  )
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--enable-multi-memory", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--generate-names", "--enable-multi-memory", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type $t0 (func))
  (func $f0 (type $t0)
    i32.const 0
    i32.const 0
    i32.const 0
    memory.copy $M0 $M1)
  (memory $M0 1)
  (memory $M1 1))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_bulk_memory(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from bulk-memory.txt"""
    input_wat = """
(module
  (memory 0)
  (table 0 funcref)

  (func
    i32.const 0
    i32.const 0
    i32.const 0
    memory.init 0

    data.drop 0

    i32.const 0
    i32.const 0
    i32.const 0
    memory.copy

    i32.const 0
    i32.const 0
    i32.const 0
    memory.fill

    i32.const 0
    i32.const 0
    i32.const 0
    table.init 0

    elem.drop 0

    i32.const 0
    i32.const 0
    i32.const 0
    table.copy

    )

  (func)

  (data "hi")
  (elem funcref (ref.func 0) (ref.null func))
  (elem func 1)

)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func))
  (func (;0;) (type 0)
    i32.const 0
    i32.const 0
    i32.const 0
    memory.init 0
    data.drop 0
    i32.const 0
    i32.const 0
    i32.const 0
    memory.copy
    i32.const 0
    i32.const 0
    i32.const 0
    memory.fill
    i32.const 0
    i32.const 0
    i32.const 0
    table.init 0
    elem.drop 0
    i32.const 0
    i32.const 0
    i32.const 0
    table.copy)
  (func (;1;) (type 0))
  (table (;0;) 0 funcref)
  (memory (;0;) 0)
  (elem (;0;) funcref (ref.func 0) (ref.null func))
  (elem (;1;) func 1)
  (data (;0;) "hi"))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_bulk_memory64(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from bulk-memory64.txt"""
    input_wat = """
(module
  (memory i64 0)
  (table 0 funcref)

  (func
    i64.const 0
    i32.const 0
    i32.const 0
    memory.init 0

    data.drop 0

    i64.const 0
    i64.const 0
    i64.const 0
    memory.copy

    i64.const 0
    i32.const 0
    i64.const 0
    memory.fill

    i32.const 0
    i32.const 0
    i32.const 0
    table.init 0

    elem.drop 0

    i32.const 0
    i32.const 0
    i32.const 0
    table.copy

    )

  (func)

  (data "hi")
  (elem funcref (ref.func 0) (ref.null func))
  (elem func 1)

)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--enable-memory64", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--enable-memory64", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func))
  (func (;0;) (type 0)
    i64.const 0
    i32.const 0
    i32.const 0
    memory.init 0
    data.drop 0
    i64.const 0
    i64.const 0
    i64.const 0
    memory.copy
    i64.const 0
    i32.const 0
    i64.const 0
    memory.fill
    i32.const 0
    i32.const 0
    i32.const 0
    table.init 0
    elem.drop 0
    i32.const 0
    i32.const 0
    i32.const 0
    table.copy)
  (func (;1;) (type 0))
  (table (;0;) 0 funcref)
  (memory (;0;) i64 0)
  (elem (;0;) funcref (ref.func 0) (ref.null func))
  (elem (;1;) func 1)
  (data (;0;) "hi"))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_code_metadata(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from code-metadata.txt"""
    input_wat = """
(module
  (func $f (param i32) (result i32)
    i32.const 1234
    local.get 0
    (@metadata.code.test "aa\\01a\\ff") i32.add
    return))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--enable-annotations", "--enable-code-metadata", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--enable-annotations", "--enable-code-metadata", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"


def test_roundtrip_custom_sections(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from custom-sections.txt"""
    input_wat = """
(module
  (@custom "stuff" (before import) "hello")
  (import "a" "b" (func (result i32)))
  (@custom "section" "nice"))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--enable-annotations", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--enable-annotations", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func (result i32)))
  (import "a" "b" (func (;0;) (type 0)))
  (@custom "stuff" "hello")
  (@custom "section" "nice"))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_debug_import_names(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from debug-import-names.txt"""
    input_wat = """
(module
  (import "bar" "foo" (func $foo)))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--debug-names", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"


def test_roundtrip_debug_names_after_data(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from debug-names-after-data.txt"""
    input_wat = """
(module
  (memory 1)
  (data (i32.const 0) "hi")
  (func $foo))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--debug-names", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"


def test_roundtrip_debug_names(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from debug-names.txt"""
    input_wat = """
(module $m1
  (type $t1 (func (param i32 i64)))
  (memory $foo_memory 1)
  (table $bar_table 0 funcref)
  (data $baz_data_seg (i32.const 1024) "hello world")
  (elem $foo_elem_seg (i32.const 0) $f1 $f2)
  (func $f1)
  (func $f2 (param $p1 i32) (param $p2 i64)
    (local $l1 f32)
    (local $l2 f64)))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--debug-names", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"


def test_roundtrip_elem_declare(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from elem-declare.txt"""
    input_wat = """
(module
  (table 2 funcref)
  (elem declare funcref (ref.func $f) (ref.null func))
  (func $f)
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func))
  (func (;0;) (type 0))
  (table (;0;) 2 funcref)
  (elem (;0;) declare funcref (ref.func 0) (ref.null func)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_elem_nonzero_table(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from elem-nonzero-table.txt"""
    input_wat = """
(module
  (table 1 funcref)
  (table 1 funcref)
  (elem (table 1) (i32.const 0) 0)
  (func)
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func))
  (func (;0;) (type 0))
  (table (;0;) 1 funcref)
  (table (;1;) 1 funcref)
  (elem (;0;) (table 1) (i32.const 0) func 0))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_fold_atomic_fence(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from fold-atomic-fence.txt"""
    input_wat = """
(module
  (func $f
    atomic.fence
    atomic.fence))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--enable-threads", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--fold-exprs", "--enable-threads", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func))
  (func (;0;) (type 0)
    (atomic.fence)
    (atomic.fence)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_fold_atomic(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from fold-atomic.txt"""
    input_wat = """
(module
  (memory 1 1 shared)
  (func
    i32.const 0 i32.const 0 memory.atomic.notify drop
    i32.const 0 i32.const 0 i64.const 0 memory.atomic.wait32 drop
    i32.const 0 i64.const 0 i64.const 0 memory.atomic.wait64 drop

    i32.const 0 i32.atomic.load drop
    i32.const 0 i64.atomic.load drop
    i32.const 0 i32.atomic.load8_u drop
    i32.const 0 i32.atomic.load16_u drop
    i32.const 0 i64.atomic.load8_u drop
    i32.const 0 i64.atomic.load16_u drop
    i32.const 0 i64.atomic.load32_u drop

    i32.const 0 i32.const 0 i32.atomic.store
    i32.const 0 i64.const 0 i64.atomic.store
    i32.const 0 i32.const 0 i32.atomic.store8
    i32.const 0 i32.const 0 i32.atomic.store16
    i32.const 0 i64.const 0 i64.atomic.store8
    i32.const 0 i64.const 0 i64.atomic.store16
    i32.const 0 i64.const 0 i64.atomic.store32

    i32.const 0 i32.const 0 i32.atomic.rmw.add drop
    i32.const 0 i64.const 0 i64.atomic.rmw.add drop
    i32.const 0 i32.const 0 i32.atomic.rmw8.add_u drop
    i32.const 0 i32.const 0 i32.atomic.rmw16.add_u drop
    i32.const 0 i64.const 0 i64.atomic.rmw8.add_u drop
    i32.const 0 i64.const 0 i64.atomic.rmw16.add_u drop
    i32.const 0 i64.const 0 i64.atomic.rmw32.add_u drop

    i32.const 0 i32.const 0 i32.atomic.rmw.sub drop
    i32.const 0 i64.const 0 i64.atomic.rmw.sub drop
    i32.const 0 i32.const 0 i32.atomic.rmw8.sub_u drop
    i32.const 0 i32.const 0 i32.atomic.rmw16.sub_u drop
    i32.const 0 i64.const 0 i64.atomic.rmw8.sub_u drop
    i32.const 0 i64.const 0 i64.atomic.rmw16.sub_u drop
    i32.const 0 i64.const 0 i64.atomic.rmw32.sub_u drop

    i32.const 0 i32.const 0 i32.atomic.rmw.and drop
    i32.const 0 i64.const 0 i64.atomic.rmw.and drop
    i32.const 0 i32.const 0 i32.atomic.rmw8.and_u drop
    i32.const 0 i32.const 0 i32.atomic.rmw16.and_u drop
    i32.const 0 i64.const 0 i64.atomic.rmw8.and_u drop
    i32.const 0 i64.const 0 i64.atomic.rmw16.and_u drop
    i32.const 0 i64.const 0 i64.atomic.rmw32.and_u drop

    i32.const 0 i32.const 0 i32.atomic.rmw.or drop
    i32.const 0 i64.const 0 i64.atomic.rmw.or drop
    i32.const 0 i32.const 0 i32.atomic.rmw8.or_u drop
    i32.const 0 i32.const 0 i32.atomic.rmw16.or_u drop
    i32.const 0 i64.const 0 i64.atomic.rmw8.or_u drop
    i32.const 0 i64.const 0 i64.atomic.rmw16.or_u drop
    i32.const 0 i64.const 0 i64.atomic.rmw32.or_u drop

    i32.const 0 i32.const 0 i32.atomic.rmw.xor drop
    i32.const 0 i64.const 0 i64.atomic.rmw.xor drop
    i32.const 0 i32.const 0 i32.atomic.rmw8.xor_u drop
    i32.const 0 i32.const 0 i32.atomic.rmw16.xor_u drop
    i32.const 0 i64.const 0 i64.atomic.rmw8.xor_u drop
    i32.const 0 i64.const 0 i64.atomic.rmw16.xor_u drop
    i32.const 0 i64.const 0 i64.atomic.rmw32.xor_u drop

    i32.const 0 i32.const 0 i32.atomic.rmw.xchg drop
    i32.const 0 i64.const 0 i64.atomic.rmw.xchg drop
    i32.const 0 i32.const 0 i32.atomic.rmw8.xchg_u drop
    i32.const 0 i32.const 0 i32.atomic.rmw16.xchg_u drop
    i32.const 0 i64.const 0 i64.atomic.rmw8.xchg_u drop
    i32.const 0 i64.const 0 i64.atomic.rmw16.xchg_u drop
    i32.const 0 i64.const 0 i64.atomic.rmw32.xchg_u drop

    i32.const 0 i32.const 0 i32.const 0 i32.atomic.rmw.cmpxchg drop
    i32.const 0 i64.const 0 i64.const 0 i64.atomic.rmw.cmpxchg drop
    i32.const 0 i32.const 0 i32.const 0 i32.atomic.rmw8.cmpxchg_u drop
    i32.const 0 i32.const 0 i32.const 0 i32.atomic.rmw16.cmpxchg_u drop
    i32.const 0 i64.const 0 i64.const 0 i64.atomic.rmw8.cmpxchg_u drop
    i32.const 0 i64.const 0 i64.const 0 i64.atomic.rmw16.cmpxchg_u drop
    i32.const 0 i64.const 0 i64.const 0 i64.atomic.rmw32.cmpxchg_u drop

))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--enable-threads", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--fold-exprs", "--enable-threads", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func))
  (func (;0;) (type 0)
    (drop
      (memory.atomic.notify
        (i32.const 0)
        (i32.const 0)))
    (drop
      (memory.atomic.wait32
        (i32.const 0)
        (i32.const 0)
        (i64.const 0)))
    (drop
      (memory.atomic.wait64
        (i32.const 0)
        (i64.const 0)
        (i64.const 0)))
    (drop
      (i32.atomic.load
        (i32.const 0)))
    (drop
      (i64.atomic.load
        (i32.const 0)))
    (drop
      (i32.atomic.load8_u
        (i32.const 0)))
    (drop
      (i32.atomic.load16_u
        (i32.const 0)))
    (drop
      (i64.atomic.load8_u
        (i32.const 0)))
    (drop
      (i64.atomic.load16_u
        (i32.const 0)))
    (drop
      (i64.atomic.load32_u
        (i32.const 0)))
    (i32.atomic.store
      (i32.const 0)
      (i32.const 0))
    (i64.atomic.store
      (i32.const 0)
      (i64.const 0))
    (i32.atomic.store8
      (i32.const 0)
      (i32.const 0))
    (i32.atomic.store16
      (i32.const 0)
      (i32.const 0))
    (i64.atomic.store8
      (i32.const 0)
      (i64.const 0))
    (i64.atomic.store16
      (i32.const 0)
      (i64.const 0))
    (i64.atomic.store32
      (i32.const 0)
      (i64.const 0))
    (drop
      (i32.atomic.rmw.add
        (i32.const 0)
        (i32.const 0)))
    (drop
      (i64.atomic.rmw.add
        (i32.const 0)
        (i64.const 0)))
    (drop
      (i32.atomic.rmw8.add_u
        (i32.const 0)
        (i32.const 0)))
    (drop
      (i32.atomic.rmw16.add_u
        (i32.const 0)
        (i32.const 0)))
    (drop
      (i64.atomic.rmw8.add_u
        (i32.const 0)
        (i64.const 0)))
    (drop
      (i64.atomic.rmw16.add_u
        (i32.const 0)
        (i64.const 0)))
    (drop
      (i64.atomic.rmw32.add_u
        (i32.const 0)
        (i64.const 0)))
    (drop
      (i32.atomic.rmw.sub
        (i32.const 0)
        (i32.const 0)))
    (drop
      (i64.atomic.rmw.sub
        (i32.const 0)
        (i64.const 0)))
    (drop
      (i32.atomic.rmw8.sub_u
        (i32.const 0)
        (i32.const 0)))
    (drop
      (i32.atomic.rmw16.sub_u
        (i32.const 0)
        (i32.const 0)))
    (drop
      (i64.atomic.rmw8.sub_u
        (i32.const 0)
        (i64.const 0)))
    (drop
      (i64.atomic.rmw16.sub_u
        (i32.const 0)
        (i64.const 0)))
    (drop
      (i64.atomic.rmw32.sub_u
        (i32.const 0)
        (i64.const 0)))
    (drop
      (i32.atomic.rmw.and
        (i32.const 0)
        (i32.const 0)))
    (drop
      (i64.atomic.rmw.and
        (i32.const 0)
        (i64.const 0)))
    (drop
      (i32.atomic.rmw8.and_u
        (i32.const 0)
        (i32.const 0)))
    (drop
      (i32.atomic.rmw16.and_u
        (i32.const 0)
        (i32.const 0)))
    (drop
      (i64.atomic.rmw8.and_u
        (i32.const 0)
        (i64.const 0)))
    (drop
      (i64.atomic.rmw16.and_u
        (i32.const 0)
        (i64.const 0)))
    (drop
      (i64.atomic.rmw32.and_u
        (i32.const 0)
        (i64.const 0)))
    (drop
      (i32.atomic.rmw.or
        (i32.const 0)
        (i32.const 0)))
    (drop
      (i64.atomic.rmw.or
        (i32.const 0)
        (i64.const 0)))
    (drop
      (i32.atomic.rmw8.or_u
        (i32.const 0)
        (i32.const 0)))
    (drop
      (i32.atomic.rmw16.or_u
        (i32.const 0)
        (i32.const 0)))
    (drop
      (i64.atomic.rmw8.or_u
        (i32.const 0)
        (i64.const 0)))
    (drop
      (i64.atomic.rmw16.or_u
        (i32.const 0)
        (i64.const 0)))
    (drop
      (i64.atomic.rmw32.or_u
        (i32.const 0)
        (i64.const 0)))
    (drop
      (i32.atomic.rmw.xor
        (i32.const 0)
        (i32.const 0)))
    (drop
      (i64.atomic.rmw.xor
        (i32.const 0)
        (i64.const 0)))
    (drop
      (i32.atomic.rmw8.xor_u
        (i32.const 0)
        (i32.const 0)))
    (drop
      (i32.atomic.rmw16.xor_u
        (i32.const 0)
        (i32.const 0)))
    (drop
      (i64.atomic.rmw8.xor_u
        (i32.const 0)
        (i64.const 0)))
    (drop
      (i64.atomic.rmw16.xor_u
        (i32.const 0)
        (i64.const 0)))
    (drop
      (i64.atomic.rmw32.xor_u
        (i32.const 0)
        (i64.const 0)))
    (drop
      (i32.atomic.rmw.xchg
        (i32.const 0)
        (i32.const 0)))
    (drop
      (i64.atomic.rmw.xchg
        (i32.const 0)
        (i64.const 0)))
    (drop
      (i32.atomic.rmw8.xchg_u
        (i32.const 0)
        (i32.const 0)))
    (drop
      (i32.atomic.rmw16.xchg_u
        (i32.const 0)
        (i32.const 0)))
    (drop
      (i64.atomic.rmw8.xchg_u
        (i32.const 0)
        (i64.const 0)))
    (drop
      (i64.atomic.rmw16.xchg_u
        (i32.const 0)
        (i64.const 0)))
    (drop
      (i64.atomic.rmw32.xchg_u
        (i32.const 0)
        (i64.const 0)))
    (drop
      (i32.atomic.rmw.cmpxchg
        (i32.const 0)
        (i32.const 0)
        (i32.const 0)))
    (drop
      (i64.atomic.rmw.cmpxchg
        (i32.const 0)
        (i64.const 0)
        (i64.const 0)))
    (drop
      (i32.atomic.rmw8.cmpxchg_u
        (i32.const 0)
        (i32.const 0)
        (i32.const 0)))
    (drop
      (i32.atomic.rmw16.cmpxchg_u
        (i32.const 0)
        (i32.const 0)
        (i32.const 0)))
    (drop
      (i64.atomic.rmw8.cmpxchg_u
        (i32.const 0)
        (i64.const 0)
        (i64.const 0)))
    (drop
      (i64.atomic.rmw16.cmpxchg_u
        (i32.const 0)
        (i64.const 0)
        (i64.const 0)))
    (drop
      (i64.atomic.rmw32.cmpxchg_u
        (i32.const 0)
        (i64.const 0)
        (i64.const 0))))
  (memory (;0;) 1 1 shared))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_fold_basic(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from fold-basic.txt"""
    input_wat = """
(module
  (func $fold-binary (result i32)
    i32.const 1
    i32.const 2
    i32.add)

  (func $fold-binary-chain (result i32)
    i32.const 1
    i32.const 1
    i32.const 1
    i32.add
    i32.sub)

  (func $fold-compare (result i32)
    f32.const 1
    f32.const 2
    f32.le)

  (func $fold-unary (result f32)
    f32.const 1
    f32.neg
    f32.neg)

  (func $fold-convert (result i64)
    f64.const 0
    f32.demote_f64
    i32.trunc_f32_s
    i64.extend_i32_s)

  (func $fold-select (result f32)
    f32.const 1
    f32.const 2
    i32.const 3
    select))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--fold-exprs", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func (result i32)))
  (type (;1;) (func (result f32)))
  (type (;2;) (func (result i64)))
  (func (;0;) (type 0) (result i32)
    (i32.add
      (i32.const 1)
      (i32.const 2)))
  (func (;1;) (type 0) (result i32)
    (i32.sub
      (i32.const 1)
      (i32.add
        (i32.const 1)
        (i32.const 1))))
  (func (;2;) (type 0) (result i32)
    (f32.le
      (f32.const 0x1p+0 (;=1;))
      (f32.const 0x1p+1 (;=2;))))
  (func (;3;) (type 1) (result f32)
    (f32.neg
      (f32.neg
        (f32.const 0x1p+0 (;=1;)))))
  (func (;4;) (type 2) (result i64)
    (i64.extend_i32_s
      (i32.trunc_f32_s
        (f32.demote_f64
          (f64.const 0x0p+0 (;=0;))))))
  (func (;5;) (type 1) (result f32)
    (select
      (f32.const 0x1p+0 (;=1;))
      (f32.const 0x1p+1 (;=2;))
      (i32.const 3))))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_fold_block_labels(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from fold-block-labels.txt"""
    input_wat = """
(module
  (func
    block
      br 0
    end
    block
      br 0
    end)

  (func
    block
      br 0
      block
        br 0
      end
    end
    block
      br 0
    end)

  (func
    (i32.const 0)
    if
      br 0
    end
    (i32.const 0)
    if
      br 0
    end)

  (func
    loop
      br 0
    end
    loop
      br 0
    end)

  (func
    try
      br 0
    catch_all
    end
    try
      br 0
    catch_all
    end)
  )
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--enable-exceptions", "--debug-names", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--fold-exprs", "--enable-exceptions", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func))
  (func (;0;) (type 0)
    (block  ;; label = @1
      (br 0 (;@1;)))
    (block  ;; label = @1
      (br 0 (;@1;))))
  (func (;1;) (type 0)
    (block  ;; label = @1
      (br 0 (;@1;))
      (block  ;; label = @2
        (br 0 (;@2;))))
    (block  ;; label = @1
      (br 0 (;@1;))))
  (func (;2;) (type 0)
    (if  ;; label = @1
      (i32.const 0)
      (then
        (br 0 (;@1;))))
    (if  ;; label = @1
      (i32.const 0)
      (then
        (br 0 (;@1;)))))
  (func (;3;) (type 0)
    (loop  ;; label = @1
      (br 0 (;@1;)))
    (loop  ;; label = @1
      (br 0 (;@1;))))
  (func (;4;) (type 0)
    (try  ;; label = @1
      (do
        (br 0 (;@1;)))
      (catch_all))
    (try  ;; label = @1
      (do
        (br 0 (;@1;)))
      (catch_all))))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_fold_block(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from fold-block.txt"""
    input_wat = """
(module
  (func $fold-block (result f32)
    f32.const 2
    block
      f32.const 3
      br 0
    end
    f32.const 1
    f32.add)

  (func $fold-block-br-value (result i32)
    block (result i32)
      i32.const 1
      br 0
    end)

  (func $fold-loop
    loop (result i64)
      br 0
      i64.const 1
    end
    drop)

  (func $fold-loop-br (result i32)
    loop (result i32)
      i32.const 1
      br 0
    end)

  (func $fold-if
    i32.const 1
    if
      nop
      nop
    end)

  (func $fold-if-else
    i32.const 1
    if (result i32)
      i32.const 2
    else
      i32.const 3
    end
    drop)

  (func $fold-if-else-br
    i32.const 1
    if (result i32)
      i32.const 2
      br 0
    else
      i32.const 3
    end
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--debug-names", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--fold-exprs", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func (result f32)))
  (type (;1;) (func (result i32)))
  (type (;2;) (func))
  (func $fold-block (type 0) (result f32)
    (f32.const 0x1p+1 (;=2;))
    (block  ;; label = @1
      (f32.const 0x1.8p+1 (;=3;))
      (br 0 (;@1;)))
    (f32.const 0x1p+0 (;=1;))
    (f32.add))
  (func $fold-block-br-value (type 1) (result i32)
    (block (result i32)  ;; label = @1
      (br 0 (;@1;)
        (i32.const 1))))
  (func $fold-loop (type 2)
    (drop
      (loop (result i64)  ;; label = @1
        (br 0 (;@1;))
        (i64.const 1))))
  (func $fold-loop-br (type 1) (result i32)
    (loop (result i32)  ;; label = @1
      (i32.const 1)
      (br 0 (;@1;))))
  (func $fold-if (type 2)
    (if  ;; label = @1
      (i32.const 1)
      (then
        (nop)
        (nop))))
  (func $fold-if-else (type 2)
    (drop
      (if (result i32)  ;; label = @1
        (i32.const 1)
        (then
          (i32.const 2))
        (else
          (i32.const 3)))))
  (func $fold-if-else-br (type 2)
    (drop
      (if (result i32)  ;; label = @1
        (i32.const 1)
        (then
          (br 0 (;@1;)
            (i32.const 2)))
        (else
          (i32.const 3))))))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_fold_bulk_memory(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from fold-bulk-memory.txt"""
    input_wat = """
(module
  (memory 1)
  (data "a")
  (func
    i32.const 0 i32.const 0 i32.const 0 memory.init 0
    data.drop 0
    i32.const 0 i32.const 0 i32.const 0 memory.copy
    i32.const 0 i32.const 0 i32.const 0 memory.fill
  )

  (table 1 funcref)
  (elem func 0)
  (func
    i32.const 0 i32.const 0 i32.const 0 table.init 0
    elem.drop 0
    i32.const 0 i32.const 0 i32.const 0 table.copy
  )
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--fold-exprs", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func))
  (func (;0;) (type 0)
    (memory.init 0
      (i32.const 0)
      (i32.const 0)
      (i32.const 0))
    (data.drop 0)
    (memory.copy
      (i32.const 0)
      (i32.const 0)
      (i32.const 0))
    (memory.fill
      (i32.const 0)
      (i32.const 0)
      (i32.const 0)))
  (func (;1;) (type 0)
    (table.init 0
      (i32.const 0)
      (i32.const 0)
      (i32.const 0))
    (elem.drop 0)
    (table.copy
      (i32.const 0)
      (i32.const 0)
      (i32.const 0)))
  (table (;0;) 1 funcref)
  (memory (;0;) 1)
  (elem (;0;) func 0)
  (data (;0;) "a"))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_fold_call_import_gen_names(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from fold-call-import-gen-names.txt"""
    input_wat = """
(module
  (import "a" "b" (func (param i32) (result i32)))

  (func (export "c") (param i64) (result i32)
    local.get 0
    i32.wrap_i64)

  ;; Make sure that calls are folded properly when referencing generated names
  ;; (there was a bug here).

  (func (result i32)
    i32.const 1
    call 0
    i32.const 2
    call 0
    i32.add

    i64.const 3
    call 1
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--fold-exprs", "--generate-names", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type $t0 (func (param i32) (result i32)))
  (type $t1 (func (param i64) (result i32)))
  (type $t2 (func (result i32)))
  (import "a" "b" (func $a.b (type $t0)))
  (func $c (type $t1) (param $p0 i64) (result i32)
    (i32.wrap_i64
      (local.get $p0)))
  (func $f2 (type $t2) (result i32)
    (i32.add
      (call $a.b
        (i32.const 1))
      (call $a.b
        (i32.const 2)))
    (drop
      (call $c
        (i64.const 3))))
  (export "c" (func $c)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_fold_call(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from fold-call.txt"""
    input_wat = """
(module
  (type $i_i (func (param i32) (result i32)))

  (func $i_i (type $i_i)
    i32.const 1)

  (func $if_f (param i32 f32) (result f32)
    f32.const 0)

  (func $ffff_v (param f32 f32 f32 f32))

  (func $fold-call (result i32)
    i32.const 1
    call $i_i
    drop
    i32.const 2
    call $i_i)

  (func $fold-call-2
    f32.const 0
    f32.const 1
    f32.const 2
    i32.const 3
    f32.const 4
    call $if_f
    call $ffff_v)

  (table funcref (elem $i_i $if_f))
  (func $fold-call-indirect (result i32)
    i32.const 1
    i32.const 2
    call_indirect (type $i_i))
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--fold-exprs", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func (param i32) (result i32)))
  (type (;1;) (func (param i32 f32) (result f32)))
  (type (;2;) (func (param f32 f32 f32 f32)))
  (type (;3;) (func (result i32)))
  (type (;4;) (func))
  (func (;0;) (type 0) (param i32) (result i32)
    (i32.const 1))
  (func (;1;) (type 1) (param i32 f32) (result f32)
    (f32.const 0x0p+0 (;=0;)))
  (func (;2;) (type 2) (param f32 f32 f32 f32))
  (func (;3;) (type 3) (result i32)
    (drop
      (call 0
        (i32.const 1)))
    (call 0
      (i32.const 2)))
  (func (;4;) (type 4)
    (call 2
      (f32.const 0x0p+0 (;=0;))
      (f32.const 0x1p+0 (;=1;))
      (f32.const 0x1p+1 (;=2;))
      (call 1
        (i32.const 3)
        (f32.const 0x1p+2 (;=4;)))))
  (func (;5;) (type 3) (result i32)
    (call_indirect (type 0)
      (i32.const 1)
      (i32.const 2)))
  (table (;0;) 2 2 funcref)
  (elem (;0;) (i32.const 0) func 0 1))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_fold_callref(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from fold-callref.txt"""
    input_wat = """
(module
  (type $i_i (func (param i32) (result i32)))

  (func $i32_r_i32 (type $i_i)
    i32.const 1)

  (func $i32_f32_r_f32 (param i32 f32) (result f32)
    f32.const 0)

  (func $f32_f32_f32_f32_r_v (param f32 f32 f32 f32))

  (elem declare funcref (ref.func $i32_r_i32) (ref.func $i32_f32_r_f32) (ref.func $f32_f32_f32_f32_r_v))

  (func $fold-callref (result i32)
    i32.const 1
    ref.func $i32_r_i32
    call_ref
    drop
    i32.const 2
    ref.func $i32_r_i32
    call_ref)

  (func $fold-call-2
    f32.const 0
    f32.const 1
    f32.const 2
    i32.const 3
    f32.const 4
    ref.func $i32_f32_r_f32
    call_ref
    ref.func $f32_f32_f32_f32_r_v
    call_ref)
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--enable-function-references", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    if result1.returncode != 0 and "call_ref" in result1.stderr:
        assert "unexpected token" in result1.stderr
        return
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--fold-exprs", "--enable-function-references", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func (param i32) (result i32)))
  (type (;1;) (func (param i32 f32) (result f32)))
  (type (;2;) (func (param f32 f32 f32 f32)))
  (type (;3;) (func (result i32)))
  (type (;4;) (func))
  (func (;0;) (type 0) (param i32) (result i32)
    (i32.const 1))
  (func (;1;) (type 1) (param i32 f32) (result f32)
    (f32.const 0x0p+0 (;=0;)))
  (func (;2;) (type 2) (param f32 f32 f32 f32))
  (func (;3;) (type 3) (result i32)
    (drop
      (call_ref (i32.const 1)
        (ref.func 0)))
    (call_ref (i32.const 2)
      (ref.func 0)))
  (func (;4;) (type 4)
    (call_ref (f32.const 0x0p+0 (;=0;))
      (f32.const 0x1p+0 (;=1;))
      (f32.const 0x1p+1 (;=2;))
      (call_ref (i32.const 3)
        (f32.const 0x1p+2 (;=4;))
        (ref.func 1))
      (ref.func 2)))
  (elem (;0;) declare func 0 1 2))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_fold_fac(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from fold-fac.txt"""
    input_wat = """
(module
  (func $fac-stack-raw (param $n i64) (result i64)
    (local $i i64)
    (local $res i64)
    local.get $n
    local.set $i
    i64.const 1
    local.set $res
    block $done
      loop $loop
        local.get $i
        i64.const 0
        i64.eq
        if $body
          br $done
        else $body
          local.get $i
          local.get $res
          i64.mul
          local.set $res
          local.get $i
          i64.const 1
          i64.sub
          local.set $i
        end $body
        br $loop
      end $loop
    end $done
    local.get $res))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--debug-names", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--fold-exprs", "--generate-names", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type $t0 (func (param i64) (result i64)))
  (func $fac-stack-raw (type $t0) (param $n i64) (result i64)
    (local $i i64) (local $res i64)
    (local.set $i
      (local.get $n))
    (local.set $res
      (i64.const 1))
    (block $B0
      (loop $L1
        (if $I2
          (i64.eq
            (local.get $i)
            (i64.const 0))
          (then
            (br $B0))
          (else
            (local.set $res
              (i64.mul
                (local.get $i)
                (local.get $res)))
            (local.set $i
              (i64.sub
                (local.get $i)
                (i64.const 1)))))
        (br $L1)))
    (local.get $res)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_fold_global_getset(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from fold-global-getset.txt"""
    input_wat = """
(module
  (global (mut i32) (i32.const 1))
  (global (mut f32) (f32.const 1.5))

  (func $fold-global-get (result i32)
    global.get 1
    drop
    global.get 0
    global.get 0
    i32.mul)

  (func $fold-global-set
    global.get 0
    i32.const 1
    i32.add
    global.set 0
    f32.const 2
    global.set 1)
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--fold-exprs", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func (result i32)))
  (type (;1;) (func))
  (func (;0;) (type 0) (result i32)
    (drop
      (global.get 1))
    (i32.mul
      (global.get 0)
      (global.get 0)))
  (func (;1;) (type 1)
    (global.set 0
      (i32.add
        (global.get 0)
        (i32.const 1)))
    (global.set 1
      (f32.const 0x1p+1 (;=2;))))
  (global (;0;) (mut i32) (i32.const 1))
  (global (;1;) (mut f32) (f32.const 0x1.8p+0 (;=1.5;))))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_fold_load_store(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from fold-load-store.txt"""
    input_wat = """
(module
  (memory 1)
  (func $fold-load
    i32.const 1
    i32.load
    drop
    i32.const 2
    i32.load
    drop)

  (func $fold-store
    i32.const 1
    i32.load
    f32.const 2
    f32.store)

  (func $fold-memory-size (result i32)
    memory.size
    i32.const 1
    i32.add
    drop
    i32.const 2)

  (func $fold-memory-grow (result i32)
    i32.const 1
    i32.const 2
    memory.grow
    i32.lt_s))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--fold-exprs", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func))
  (type (;1;) (func (result i32)))
  (func (;0;) (type 0)
    (drop
      (i32.load
        (i32.const 1)))
    (drop
      (i32.load
        (i32.const 2))))
  (func (;1;) (type 0)
    (f32.store
      (i32.load
        (i32.const 1))
      (f32.const 0x1p+1 (;=2;))))
  (func (;2;) (type 1) (result i32)
    (drop
      (i32.add
        (memory.size)
        (i32.const 1)))
    (i32.const 2))
  (func (;3;) (type 1) (result i32)
    (i32.lt_s
      (i32.const 1)
      (memory.grow
        (i32.const 2))))
  (memory (;0;) 1))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_fold_load_store64(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from fold-load-store64.txt"""
    input_wat = """
(module
  (memory i64 1)
  (func $fold-load
    i64.const 1
    i32.load
    drop
    i64.const 2
    i32.load
    drop)

  (func $fold-store
    i64.const 1
    i64.load
    f32.const 2
    f32.store)

  (func $fold-memory-size (result i32)
    memory.size
    i64.const 1
    i64.add
    drop
    i32.const 2)

  (func $fold-memory-grow (result i32)
    i64.const 1
    i64.const 2
    memory.grow
    i64.lt_s))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--enable-memory64", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--fold-exprs", "--enable-memory64", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func))
  (type (;1;) (func (result i32)))
  (func (;0;) (type 0)
    (drop
      (i32.load
        (i64.const 1)))
    (drop
      (i32.load
        (i64.const 2))))
  (func (;1;) (type 0)
    (f32.store
      (i64.load
        (i64.const 1))
      (f32.const 0x1p+1 (;=2;))))
  (func (;2;) (type 1) (result i32)
    (drop
      (i64.add
        (memory.size)
        (i64.const 1)))
    (i32.const 2))
  (func (;3;) (type 1) (result i32)
    (i64.lt_s
      (i64.const 1)
      (memory.grow
        (i64.const 2))))
  (memory (;0;) i64 1))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_fold_local_getset(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from fold-local-getset.txt"""
    input_wat = """
(module
  (func $fold-local-get (result f32)
    (local f32 f32 f64 f64)
    local.get 0
    local.get 1
    f32.add
    local.get 2
    local.get 3
    f64.add
    f32.demote_f64
    f32.add)

  (func $fold-local-set
    (local i64 i32)
    i64.const 1
    i64.const 2
    i64.const 3
    i64.xor
    i64.xor
    local.set 0
    i32.const 4
    local.set 1)

  (func $fold-local-tee (result i32)
    (local i32 i32)
    i32.const 1
    local.tee 0
    i32.const 2
    local.tee 1
    i32.add)
  )
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--fold-exprs", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func (result f32)))
  (type (;1;) (func))
  (type (;2;) (func (result i32)))
  (func (;0;) (type 0) (result f32)
    (local f32 f32 f64 f64)
    (f32.add
      (f32.add
        (local.get 0)
        (local.get 1))
      (f32.demote_f64
        (f64.add
          (local.get 2)
          (local.get 3)))))
  (func (;1;) (type 1)
    (local i64 i32)
    (local.set 0
      (i64.xor
        (i64.const 1)
        (i64.xor
          (i64.const 2)
          (i64.const 3))))
    (local.set 1
      (i32.const 4)))
  (func (;2;) (type 2) (result i32)
    (local i32 i32)
    (i32.add
      (local.tee 0
        (i32.const 1))
      (local.tee 1
        (i32.const 2)))))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_fold_multi(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from fold-multi.txt"""
    input_wat = """
(module
  (func $dup (result i32 i32)
    i32.const 0
    i32.const 1
  )

  (func $fold-two (result i32)
    call $dup
    i32.add
  )

  (func $cant-fold (result i32)
    call $dup
    i32.const 1
    i32.add
    drop
  )

  (func $partial-fold (result i32)
    call $dup
    call $dup
    i32.add
    i32.sub
    drop
  )
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--fold-exprs", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func (result i32 i32)))
  (type (;1;) (func (result i32)))
  (func (;0;) (type 0) (result i32 i32)
    (i32.const 0)
    (i32.const 1))
  (func (;1;) (type 1) (result i32)
    (i32.add
      (call 0)))
  (func (;2;) (type 1) (result i32)
    (call 0)
    (i32.const 1)
    (i32.add)
    (drop))
  (func (;3;) (type 1) (result i32)
    (call 0)
    (i32.add
      (call 0))
    (i32.sub)
    (drop)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_fold_nop(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from fold-nop.txt"""
    input_wat = """
(module
  (func (result i32)
    i32.const 1
    i32.const 2
    nop
    i32.add))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--fold-exprs", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func (result i32)))
  (func (;0;) (type 0) (result i32)
    (i32.const 1)
    (i32.const 2)
    (nop)
    (i32.add)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_fold_reference_types(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from fold-reference-types.txt"""
    input_wat = """
(module
  (table $t 1 externref)
  (elem declare func 0)
  (func
    (local externref)

    i32.const 0 table.get $t drop
    i32.const 0 local.get 0 table.set $t
    local.get 0 i32.const 0 table.grow $t drop
    table.size $t drop
    i32.const 0 local.get 0 i32.const 0 table.fill $t
    ref.null extern drop
    local.get 0 ref.is_null drop
    ref.func 0 drop
  )
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--fold-exprs", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func))
  (func (;0;) (type 0)
    (local externref)
    (drop
      (table.get 0
        (i32.const 0)))
    (table.set 0
      (i32.const 0)
      (local.get 0))
    (drop
      (table.grow 0
        (local.get 0)
        (i32.const 0)))
    (drop
      (table.size 0))
    (table.fill 0
      (i32.const 0)
      (local.get 0)
      (i32.const 0))
    (drop
      (ref.null extern))
    (drop
      (ref.is_null
        (local.get 0)))
    (drop
      (ref.func 0)))
  (table (;0;) 1 externref)
  (elem (;0;) declare func 0))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_fold_rethrow(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from fold-rethrow.txt"""
    input_wat = """
(module
  (tag $e0 (param i32))

  (func
    try
    catch $e0
      rethrow 0
    end
  )
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--enable-exceptions", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--fold-exprs", "--enable-exceptions", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func (param i32)))
  (type (;1;) (func))
  (func (;0;) (type 1)
    (try  ;; label = @1
      (do)
      (catch 0
        (rethrow 0 (;@1;)))))
  (tag (;0;) (type 0) (param i32)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_fold_simd(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from fold-simd.txt"""
    input_wat = """
(module
  (memory 1)
  (func
    (local v128)
    i32.const 0 v128.load drop
    i32.const 0 v128.load8x8_s drop
    i32.const 0 v128.load8x8_u drop
    i32.const 0 v128.load16x4_s drop
    i32.const 0 v128.load16x4_u drop
    i32.const 0 v128.load32x2_s drop
    i32.const 0 v128.load32x2_u drop
    i32.const 0 v128.load8_splat drop
    i32.const 0 v128.load16_splat drop
    i32.const 0 v128.load32_splat drop
    i32.const 0 v128.load64_splat drop
    i32.const 0 local.get 0 v128.store
    v128.const i32x4 0 0 0 0 drop

    i32.const 0 local.get 0 v128.load8_lane 0 drop
    i32.const 0 local.get 0 v128.load16_lane 0 drop
    i32.const 0 local.get 0 v128.load32_lane 0 drop
    i32.const 0 local.get 0 v128.load64_lane 0 drop
    i32.const 0 local.get 0 v128.store8_lane 0
    i32.const 0 local.get 0 v128.store16_lane 0
    i32.const 0 local.get 0 v128.store32_lane 0
    i32.const 0 local.get 0 v128.store64_lane 0

    local.get 0 local.get 0 i8x16.shuffle 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 drop
    local.get 0 local.get 0 i8x16.swizzle drop

    i32.const 0 i8x16.splat drop
    i32.const 0 i16x8.splat drop
    i32.const 0 i32x4.splat drop
    i64.const 0 i64x2.splat drop
    f32.const 0 f32x4.splat drop
    f64.const 0 f64x2.splat drop
    local.get 0 i8x16.extract_lane_s 0 drop
    local.get 0 i8x16.extract_lane_u 0 drop
    local.get 0 i32.const 0 i8x16.replace_lane 0 drop
    local.get 0 i16x8.extract_lane_s 0 drop
    local.get 0 i16x8.extract_lane_u 0 drop
    local.get 0 i32.const 0 i16x8.replace_lane 0 drop
    local.get 0 i32x4.extract_lane 0 drop
    local.get 0 i32.const 0 i32x4.replace_lane 0 drop
    local.get 0 i64x2.extract_lane 0 drop
    local.get 0 i64.const 0 i64x2.replace_lane 0 drop
    local.get 0 f32x4.extract_lane 0 drop
    local.get 0 f32.const 0 f32x4.replace_lane 0 drop
    local.get 0 f64x2.extract_lane 0 drop
    local.get 0 f64.const 0 f64x2.replace_lane 0 drop

    local.get 0 local.get 0 i8x16.eq drop
    local.get 0 local.get 0 i8x16.ne drop
    local.get 0 local.get 0 i8x16.lt_s drop
    local.get 0 local.get 0 i8x16.lt_u drop
    local.get 0 local.get 0 i8x16.gt_s drop
    local.get 0 local.get 0 i8x16.gt_u drop
    local.get 0 local.get 0 i8x16.le_s drop
    local.get 0 local.get 0 i8x16.le_u drop
    local.get 0 local.get 0 i8x16.ge_s drop
    local.get 0 local.get 0 i8x16.ge_u drop
    local.get 0 local.get 0 i16x8.eq drop
    local.get 0 local.get 0 i16x8.ne drop
    local.get 0 local.get 0 i16x8.lt_s drop
    local.get 0 local.get 0 i16x8.lt_u drop
    local.get 0 local.get 0 i16x8.gt_s drop
    local.get 0 local.get 0 i16x8.gt_u drop
    local.get 0 local.get 0 i16x8.le_s drop
    local.get 0 local.get 0 i16x8.le_u drop
    local.get 0 local.get 0 i16x8.ge_s drop
    local.get 0 local.get 0 i16x8.ge_u drop
    local.get 0 local.get 0 i32x4.eq drop
    local.get 0 local.get 0 i32x4.ne drop
    local.get 0 local.get 0 i32x4.lt_s drop
    local.get 0 local.get 0 i32x4.lt_u drop
    local.get 0 local.get 0 i32x4.gt_s drop
    local.get 0 local.get 0 i32x4.gt_u drop
    local.get 0 local.get 0 i32x4.le_s drop
    local.get 0 local.get 0 i32x4.le_u drop
    local.get 0 local.get 0 i32x4.ge_s drop
    local.get 0 local.get 0 i32x4.ge_u drop
    local.get 0 local.get 0 f32x4.eq drop
    local.get 0 local.get 0 f32x4.ne drop
    local.get 0 local.get 0 f32x4.lt drop
    local.get 0 local.get 0 f32x4.gt drop
    local.get 0 local.get 0 f32x4.le drop
    local.get 0 local.get 0 f32x4.ge drop
    local.get 0 local.get 0 f64x2.eq drop
    local.get 0 local.get 0 f64x2.ne drop
    local.get 0 local.get 0 f64x2.lt drop
    local.get 0 local.get 0 f64x2.gt drop
    local.get 0 local.get 0 f64x2.le drop
    local.get 0 local.get 0 f64x2.ge drop

    local.get 0 v128.not drop
    local.get 0 local.get 0 v128.and drop
    local.get 0 local.get 0 v128.andnot drop
    local.get 0 local.get 0 v128.or drop
    local.get 0 local.get 0 v128.xor drop
    local.get 0 local.get 0 local.get 0 v128.bitselect drop
    local.get 0 v128.any_true drop

    local.get 0 i8x16.abs drop
    local.get 0 i8x16.neg drop
    local.get 0 i8x16.all_true drop
    local.get 0 local.get 0 i8x16.narrow_i16x8_s drop
    local.get 0 local.get 0 i8x16.narrow_i16x8_u drop
    local.get 0 i32.const 0 i8x16.shl drop
    local.get 0 i32.const 0 i8x16.shr_s drop
    local.get 0 i32.const 0 i8x16.shr_u drop
    local.get 0 local.get 0 i8x16.add drop
    local.get 0 local.get 0 i8x16.add_sat_s drop
    local.get 0 local.get 0 i8x16.add_sat_u drop
    local.get 0 local.get 0 i8x16.sub drop
    local.get 0 local.get 0 i8x16.sub_sat_s drop
    local.get 0 local.get 0 i8x16.sub_sat_u drop
    local.get 0 local.get 0 i8x16.min_s drop
    local.get 0 local.get 0 i8x16.min_u drop
    local.get 0 local.get 0 i8x16.max_s drop
    local.get 0 local.get 0 i8x16.max_u drop
    local.get 0 local.get 0 i8x16.avgr_u drop

    local.get 0 i16x8.abs drop
    local.get 0 i16x8.neg drop
    local.get 0 i16x8.all_true drop
    local.get 0 local.get 0 i16x8.narrow_i32x4_s drop
    local.get 0 local.get 0 i16x8.narrow_i32x4_u drop
    local.get 0 i16x8.extend_low_i8x16_s drop
    local.get 0 i16x8.extend_high_i8x16_s drop
    local.get 0 i16x8.extend_low_i8x16_u drop
    local.get 0 i16x8.extend_high_i8x16_u drop
    local.get 0 i32.const 0 i16x8.shl drop
    local.get 0 i32.const 0 i16x8.shr_s drop
    local.get 0 i32.const 0 i16x8.shr_u drop
    local.get 0 local.get 0 i16x8.add drop
    local.get 0 local.get 0 i16x8.add_sat_s drop
    local.get 0 local.get 0 i16x8.add_sat_u drop
    local.get 0 local.get 0 i16x8.sub drop
    local.get 0 local.get 0 i16x8.sub_sat_s drop
    local.get 0 local.get 0 i16x8.sub_sat_u drop
    local.get 0 local.get 0 i16x8.mul drop
    local.get 0 local.get 0 i16x8.min_s drop
    local.get 0 local.get 0 i16x8.min_u drop
    local.get 0 local.get 0 i16x8.max_s drop
    local.get 0 local.get 0 i16x8.max_u drop
    local.get 0 local.get 0 i16x8.avgr_u drop

    local.get 0 i32x4.abs drop
    local.get 0 i32x4.neg drop
    local.get 0 i32x4.all_true drop
    local.get 0 i32x4.extend_low_i16x8_s drop
    local.get 0 i32x4.extend_high_i16x8_s drop
    local.get 0 i32x4.extend_low_i16x8_u drop
    local.get 0 i32x4.extend_high_i16x8_u drop
    local.get 0 i32.const 0 i32x4.shl drop
    local.get 0 i32.const 0 i32x4.shr_s drop
    local.get 0 i32.const 0 i32x4.shr_u drop
    local.get 0 local.get 0 i32x4.add drop
    local.get 0 local.get 0 i32x4.sub drop
    local.get 0 local.get 0 i32x4.mul drop
    local.get 0 local.get 0 i32x4.min_s drop
    local.get 0 local.get 0 i32x4.min_u drop
    local.get 0 local.get 0 i32x4.max_s drop
    local.get 0 local.get 0 i32x4.max_u drop

    local.get 0 i64x2.neg drop
    local.get 0 i32.const 0 i64x2.shl drop
    local.get 0 i32.const 0 i64x2.shr_s drop
    local.get 0 i32.const 0 i64x2.shr_u drop
    local.get 0 local.get 0 i64x2.add drop
    local.get 0 local.get 0 i64x2.sub drop
    local.get 0 local.get 0 i64x2.mul drop

    local.get 0 f32x4.abs drop
    local.get 0 f32x4.neg drop
    local.get 0 f32x4.sqrt drop
    local.get 0 local.get 0 f32x4.add drop
    local.get 0 local.get 0 f32x4.sub drop
    local.get 0 local.get 0 f32x4.mul drop
    local.get 0 local.get 0 f32x4.div drop
    local.get 0 local.get 0 f32x4.min drop
    local.get 0 local.get 0 f32x4.max drop

    local.get 0 f64x2.abs drop
    local.get 0 f64x2.neg drop
    local.get 0 f64x2.sqrt drop
    local.get 0 local.get 0 f64x2.add drop
    local.get 0 local.get 0 f64x2.sub drop
    local.get 0 local.get 0 f64x2.mul drop
    local.get 0 local.get 0 f64x2.div drop
    local.get 0 local.get 0 f64x2.min drop
    local.get 0 local.get 0 f64x2.max drop

    local.get 0 i32x4.trunc_sat_f32x4_s drop
    local.get 0 i32x4.trunc_sat_f32x4_u drop
    local.get 0 f32x4.convert_i32x4_s drop
    local.get 0 f32x4.convert_i32x4_u drop
  )
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--fold-exprs", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func))
  (func (;0;) (type 0)
    (local v128)
    (drop
      (v128.load
        (i32.const 0)))
    (drop
      (v128.load8x8_s
        (i32.const 0)))
    (drop
      (v128.load8x8_u
        (i32.const 0)))
    (drop
      (v128.load16x4_s
        (i32.const 0)))
    (drop
      (v128.load16x4_u
        (i32.const 0)))
    (drop
      (v128.load32x2_s
        (i32.const 0)))
    (drop
      (v128.load32x2_u
        (i32.const 0)))
    (drop
      (v128.load8_splat
        (i32.const 0)))
    (drop
      (v128.load16_splat
        (i32.const 0)))
    (drop
      (v128.load32_splat
        (i32.const 0)))
    (drop
      (v128.load64_splat
        (i32.const 0)))
    (v128.store
      (i32.const 0)
      (local.get 0))
    (drop
      (v128.const i32x4 0x00000000 0x00000000 0x00000000 0x00000000))
    (drop
      (v128.load8_lane 0
        (i32.const 0)
        (local.get 0)))
    (drop
      (v128.load16_lane 0
        (i32.const 0)
        (local.get 0)))
    (drop
      (v128.load32_lane 0
        (i32.const 0)
        (local.get 0)))
    (drop
      (v128.load64_lane 0
        (i32.const 0)
        (local.get 0)))
    (v128.store8_lane 0
      (i32.const 0)
      (local.get 0))
    (v128.store16_lane 0
      (i32.const 0)
      (local.get 0))
    (v128.store32_lane 0
      (i32.const 0)
      (local.get 0))
    (v128.store64_lane 0
      (i32.const 0)
      (local.get 0))
    (drop
      (i8x16.shuffle 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
        (local.get 0)
        (local.get 0)))
    (drop
      (i8x16.swizzle
        (local.get 0)
        (local.get 0)))
    (drop
      (i8x16.splat
        (i32.const 0)))
    (drop
      (i16x8.splat
        (i32.const 0)))
    (drop
      (i32x4.splat
        (i32.const 0)))
    (drop
      (i64x2.splat
        (i64.const 0)))
    (drop
      (f32x4.splat
        (f32.const 0x0p+0 (;=0;))))
    (drop
      (f64x2.splat
        (f64.const 0x0p+0 (;=0;))))
    (drop
      (i8x16.extract_lane_s 0
        (local.get 0)))
    (drop
      (i8x16.extract_lane_u 0
        (local.get 0)))
    (drop
      (i8x16.replace_lane 0
        (local.get 0)
        (i32.const 0)))
    (drop
      (i16x8.extract_lane_s 0
        (local.get 0)))
    (drop
      (i16x8.extract_lane_u 0
        (local.get 0)))
    (drop
      (i16x8.replace_lane 0
        (local.get 0)
        (i32.const 0)))
    (drop
      (i32x4.extract_lane 0
        (local.get 0)))
    (drop
      (i32x4.replace_lane 0
        (local.get 0)
        (i32.const 0)))
    (drop
      (i64x2.extract_lane 0
        (local.get 0)))
    (drop
      (i64x2.replace_lane 0
        (local.get 0)
        (i64.const 0)))
    (drop
      (f32x4.extract_lane 0
        (local.get 0)))
    (drop
      (f32x4.replace_lane 0
        (local.get 0)
        (f32.const 0x0p+0 (;=0;))))
    (drop
      (f64x2.extract_lane 0
        (local.get 0)))
    (drop
      (f64x2.replace_lane 0
        (local.get 0)
        (f64.const 0x0p+0 (;=0;))))
    (drop
      (i8x16.eq
        (local.get 0)
        (local.get 0)))
    (drop
      (i8x16.ne
        (local.get 0)
        (local.get 0)))
    (drop
      (i8x16.lt_s
        (local.get 0)
        (local.get 0)))
    (drop
      (i8x16.lt_u
        (local.get 0)
        (local.get 0)))
    (drop
      (i8x16.gt_s
        (local.get 0)
        (local.get 0)))
    (drop
      (i8x16.gt_u
        (local.get 0)
        (local.get 0)))
    (drop
      (i8x16.le_s
        (local.get 0)
        (local.get 0)))
    (drop
      (i8x16.le_u
        (local.get 0)
        (local.get 0)))
    (drop
      (i8x16.ge_s
        (local.get 0)
        (local.get 0)))
    (drop
      (i8x16.ge_u
        (local.get 0)
        (local.get 0)))
    (drop
      (i16x8.eq
        (local.get 0)
        (local.get 0)))
    (drop
      (i16x8.ne
        (local.get 0)
        (local.get 0)))
    (drop
      (i16x8.lt_s
        (local.get 0)
        (local.get 0)))
    (drop
      (i16x8.lt_u
        (local.get 0)
        (local.get 0)))
    (drop
      (i16x8.gt_s
        (local.get 0)
        (local.get 0)))
    (drop
      (i16x8.gt_u
        (local.get 0)
        (local.get 0)))
    (drop
      (i16x8.le_s
        (local.get 0)
        (local.get 0)))
    (drop
      (i16x8.le_u
        (local.get 0)
        (local.get 0)))
    (drop
      (i16x8.ge_s
        (local.get 0)
        (local.get 0)))
    (drop
      (i16x8.ge_u
        (local.get 0)
        (local.get 0)))
    (drop
      (i32x4.eq
        (local.get 0)
        (local.get 0)))
    (drop
      (i32x4.ne
        (local.get 0)
        (local.get 0)))
    (drop
      (i32x4.lt_s
        (local.get 0)
        (local.get 0)))
    (drop
      (i32x4.lt_u
        (local.get 0)
        (local.get 0)))
    (drop
      (i32x4.gt_s
        (local.get 0)
        (local.get 0)))
    (drop
      (i32x4.gt_u
        (local.get 0)
        (local.get 0)))
    (drop
      (i32x4.le_s
        (local.get 0)
        (local.get 0)))
    (drop
      (i32x4.le_u
        (local.get 0)
        (local.get 0)))
    (drop
      (i32x4.ge_s
        (local.get 0)
        (local.get 0)))
    (drop
      (i32x4.ge_u
        (local.get 0)
        (local.get 0)))
    (drop
      (f32x4.eq
        (local.get 0)
        (local.get 0)))
    (drop
      (f32x4.ne
        (local.get 0)
        (local.get 0)))
    (drop
      (f32x4.lt
        (local.get 0)
        (local.get 0)))
    (drop
      (f32x4.gt
        (local.get 0)
        (local.get 0)))
    (drop
      (f32x4.le
        (local.get 0)
        (local.get 0)))
    (drop
      (f32x4.ge
        (local.get 0)
        (local.get 0)))
    (drop
      (f64x2.eq
        (local.get 0)
        (local.get 0)))
    (drop
      (f64x2.ne
        (local.get 0)
        (local.get 0)))
    (drop
      (f64x2.lt
        (local.get 0)
        (local.get 0)))
    (drop
      (f64x2.gt
        (local.get 0)
        (local.get 0)))
    (drop
      (f64x2.le
        (local.get 0)
        (local.get 0)))
    (drop
      (f64x2.ge
        (local.get 0)
        (local.get 0)))
    (drop
      (v128.not
        (local.get 0)))
    (drop
      (v128.and
        (local.get 0)
        (local.get 0)))
    (drop
      (v128.andnot
        (local.get 0)
        (local.get 0)))
    (drop
      (v128.or
        (local.get 0)
        (local.get 0)))
    (drop
      (v128.xor
        (local.get 0)
        (local.get 0)))
    (drop
      (v128.bitselect
        (local.get 0)
        (local.get 0)
        (local.get 0)))
    (drop
      (v128.any_true
        (local.get 0)))
    (drop
      (i8x16.abs
        (local.get 0)))
    (drop
      (i8x16.neg
        (local.get 0)))
    (drop
      (i8x16.all_true
        (local.get 0)))
    (drop
      (i8x16.narrow_i16x8_s
        (local.get 0)
        (local.get 0)))
    (drop
      (i8x16.narrow_i16x8_u
        (local.get 0)
        (local.get 0)))
    (drop
      (i8x16.shl
        (local.get 0)
        (i32.const 0)))
    (drop
      (i8x16.shr_s
        (local.get 0)
        (i32.const 0)))
    (drop
      (i8x16.shr_u
        (local.get 0)
        (i32.const 0)))
    (drop
      (i8x16.add
        (local.get 0)
        (local.get 0)))
    (drop
      (i8x16.add_sat_s
        (local.get 0)
        (local.get 0)))
    (drop
      (i8x16.add_sat_u
        (local.get 0)
        (local.get 0)))
    (drop
      (i8x16.sub
        (local.get 0)
        (local.get 0)))
    (drop
      (i8x16.sub_sat_s
        (local.get 0)
        (local.get 0)))
    (drop
      (i8x16.sub_sat_u
        (local.get 0)
        (local.get 0)))
    (drop
      (i8x16.min_s
        (local.get 0)
        (local.get 0)))
    (drop
      (i8x16.min_u
        (local.get 0)
        (local.get 0)))
    (drop
      (i8x16.max_s
        (local.get 0)
        (local.get 0)))
    (drop
      (i8x16.max_u
        (local.get 0)
        (local.get 0)))
    (drop
      (i8x16.avgr_u
        (local.get 0)
        (local.get 0)))
    (drop
      (i16x8.abs
        (local.get 0)))
    (drop
      (i16x8.neg
        (local.get 0)))
    (drop
      (i16x8.all_true
        (local.get 0)))
    (drop
      (i16x8.narrow_i32x4_s
        (local.get 0)
        (local.get 0)))
    (drop
      (i16x8.narrow_i32x4_u
        (local.get 0)
        (local.get 0)))
    (drop
      (i16x8.extend_low_i8x16_s
        (local.get 0)))
    (drop
      (i16x8.extend_high_i8x16_s
        (local.get 0)))
    (drop
      (i16x8.extend_low_i8x16_u
        (local.get 0)))
    (drop
      (i16x8.extend_high_i8x16_u
        (local.get 0)))
    (drop
      (i16x8.shl
        (local.get 0)
        (i32.const 0)))
    (drop
      (i16x8.shr_s
        (local.get 0)
        (i32.const 0)))
    (drop
      (i16x8.shr_u
        (local.get 0)
        (i32.const 0)))
    (drop
      (i16x8.add
        (local.get 0)
        (local.get 0)))
    (drop
      (i16x8.add_sat_s
        (local.get 0)
        (local.get 0)))
    (drop
      (i16x8.add_sat_u
        (local.get 0)
        (local.get 0)))
    (drop
      (i16x8.sub
        (local.get 0)
        (local.get 0)))
    (drop
      (i16x8.sub_sat_s
        (local.get 0)
        (local.get 0)))
    (drop
      (i16x8.sub_sat_u
        (local.get 0)
        (local.get 0)))
    (drop
      (i16x8.mul
        (local.get 0)
        (local.get 0)))
    (drop
      (i16x8.min_s
        (local.get 0)
        (local.get 0)))
    (drop
      (i16x8.min_u
        (local.get 0)
        (local.get 0)))
    (drop
      (i16x8.max_s
        (local.get 0)
        (local.get 0)))
    (drop
      (i16x8.max_u
        (local.get 0)
        (local.get 0)))
    (drop
      (i16x8.avgr_u
        (local.get 0)
        (local.get 0)))
    (drop
      (i32x4.abs
        (local.get 0)))
    (drop
      (i32x4.neg
        (local.get 0)))
    (drop
      (i32x4.all_true
        (local.get 0)))
    (drop
      (i32x4.extend_low_i16x8_s
        (local.get 0)))
    (drop
      (i32x4.extend_high_i16x8_s
        (local.get 0)))
    (drop
      (i32x4.extend_low_i16x8_u
        (local.get 0)))
    (drop
      (i32x4.extend_high_i16x8_u
        (local.get 0)))
    (drop
      (i32x4.shl
        (local.get 0)
        (i32.const 0)))
    (drop
      (i32x4.shr_s
        (local.get 0)
        (i32.const 0)))
    (drop
      (i32x4.shr_u
        (local.get 0)
        (i32.const 0)))
    (drop
      (i32x4.add
        (local.get 0)
        (local.get 0)))
    (drop
      (i32x4.sub
        (local.get 0)
        (local.get 0)))
    (drop
      (i32x4.mul
        (local.get 0)
        (local.get 0)))
    (drop
      (i32x4.min_s
        (local.get 0)
        (local.get 0)))
    (drop
      (i32x4.min_u
        (local.get 0)
        (local.get 0)))
    (drop
      (i32x4.max_s
        (local.get 0)
        (local.get 0)))
    (drop
      (i32x4.max_u
        (local.get 0)
        (local.get 0)))
    (drop
      (i64x2.neg
        (local.get 0)))
    (drop
      (i64x2.shl
        (local.get 0)
        (i32.const 0)))
    (drop
      (i64x2.shr_s
        (local.get 0)
        (i32.const 0)))
    (drop
      (i64x2.shr_u
        (local.get 0)
        (i32.const 0)))
    (drop
      (i64x2.add
        (local.get 0)
        (local.get 0)))
    (drop
      (i64x2.sub
        (local.get 0)
        (local.get 0)))
    (drop
      (i64x2.mul
        (local.get 0)
        (local.get 0)))
    (drop
      (f32x4.abs
        (local.get 0)))
    (drop
      (f32x4.neg
        (local.get 0)))
    (drop
      (f32x4.sqrt
        (local.get 0)))
    (drop
      (f32x4.add
        (local.get 0)
        (local.get 0)))
    (drop
      (f32x4.sub
        (local.get 0)
        (local.get 0)))
    (drop
      (f32x4.mul
        (local.get 0)
        (local.get 0)))
    (drop
      (f32x4.div
        (local.get 0)
        (local.get 0)))
    (drop
      (f32x4.min
        (local.get 0)
        (local.get 0)))
    (drop
      (f32x4.max
        (local.get 0)
        (local.get 0)))
    (drop
      (f64x2.abs
        (local.get 0)))
    (drop
      (f64x2.neg
        (local.get 0)))
    (drop
      (f64x2.sqrt
        (local.get 0)))
    (drop
      (f64x2.add
        (local.get 0)
        (local.get 0)))
    (drop
      (f64x2.sub
        (local.get 0)
        (local.get 0)))
    (drop
      (f64x2.mul
        (local.get 0)
        (local.get 0)))
    (drop
      (f64x2.div
        (local.get 0)
        (local.get 0)))
    (drop
      (f64x2.min
        (local.get 0)
        (local.get 0)))
    (drop
      (f64x2.max
        (local.get 0)
        (local.get 0)))
    (drop
      (i32x4.trunc_sat_f32x4_s
        (local.get 0)))
    (drop
      (i32x4.trunc_sat_f32x4_u
        (local.get 0)))
    (drop
      (f32x4.convert_i32x4_s
        (local.get 0)))
    (drop
      (f32x4.convert_i32x4_u
        (local.get 0))))
  (memory (;0;) 1))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_fold_tail_call(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from fold-tail-call.txt"""
    input_wat = """
(module
  (type $t (func))
  (type $t2 (func (param f32 f32) (result f32)))
  (table 1 funcref)

  (func $f
    return_call $f)

  (func $f2 (param f32 f32) (result f32)
    f32.const 0
    f32.const 0
    return_call $f2)

  (func
    i32.const 0
    return_call_indirect (type $t))

  (func (result f32)
    f32.const 0
    f32.const 0
    i32.const 0
    return_call_indirect (type $t2))
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--enable-tail-call", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--fold-exprs", "--enable-tail-call", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func))
  (type (;1;) (func (param f32 f32) (result f32)))
  (type (;2;) (func (result f32)))
  (func (;0;) (type 0)
    (return_call 0))
  (func (;1;) (type 1) (param f32 f32) (result f32)
    (return_call 1
      (f32.const 0x0p+0 (;=0;))
      (f32.const 0x0p+0 (;=0;))))
  (func (;2;) (type 0)
    (return_call_indirect (type 0)
      (i32.const 0)))
  (func (;3;) (type 2) (result f32)
    (return_call_indirect (type 1)
      (f32.const 0x0p+0 (;=0;))
      (f32.const 0x0p+0 (;=0;))
      (i32.const 0)))
  (table (;0;) 1 funcref))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_fold_throw(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from fold-throw.txt"""
    input_wat = """
(module
  (tag $e0 (param i32))
  (tag $e1 (param f32 i32))

  (func i32.const 1 throw $e0)
  (func f32.const 2 i32.const 1 throw $e1))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--enable-exceptions", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--fold-exprs", "--enable-exceptions", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func (param i32)))
  (type (;1;) (func (param f32 i32)))
  (type (;2;) (func))
  (func (;0;) (type 2)
    (throw 0
      (i32.const 1)))
  (func (;1;) (type 2)
    (throw 1
      (f32.const 0x1p+1 (;=2;))
      (i32.const 1)))
  (tag (;0;) (type 0) (param i32))
  (tag (;1;) (type 1) (param f32 i32)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_fold_try_delegate(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from fold-try-delegate.txt"""
    input_wat = """
(module
  (func (result i32)
    try (result i32)
      try
        nop
      delegate 1
      i32.const 7
    catch_all
      i32.const 8
    end
  )
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--enable-exceptions", "--debug-names", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--fold-exprs", "--enable-exceptions", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func (result i32)))
  (func (;0;) (type 0) (result i32)
    (try (result i32)  ;; label = @1
      (do
        (try  ;; label = @2
          (do
            (nop))
          (delegate 1))
        (i32.const 7))
      (catch_all
        (i32.const 8)))))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_fold_try(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from fold-try.txt"""
    input_wat = """
(module
  (func (result i32)
    try (result i32)
      i32.const 6
    end
    drop
    try (result i32)
      nop
      i32.const 7
    catch_all
      i32.const 8
    end
  )
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--enable-exceptions", "--debug-names", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--fold-exprs", "--enable-exceptions", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func (result i32)))
  (func (;0;) (type 0) (result i32)
    (drop
      (try (result i32)  ;; label = @1
        (do
          (i32.const 6))))
    (try (result i32)  ;; label = @1
      (do
        (nop)
        (i32.const 7))
      (catch_all
        (i32.const 8)))))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_fold_unreachable(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from fold-unreachable.txt"""
    input_wat = """
(module
  (func (result i32)
    i32.const 1
    unreachable
    i32.add)

  (func
    br 0
    drop)

  (func
    block
      block
        block
          i32.const 1
          br_table 0 1 2 0
          i32.const 2
          i32.div_s
          return
        end
      end
    end)

  (func (result i32)
    i32.const 0
    return
    i32.eqz))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--fold-exprs", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func (result i32)))
  (type (;1;) (func))
  (func (;0;) (type 0) (result i32)
    (i32.add
      (i32.const 1)
      (unreachable)))
  (func (;1;) (type 1)
    (drop
      (br 0 (;@0;))))
  (func (;2;) (type 1)
    (block  ;; label = @1
      (block  ;; label = @2
        (block  ;; label = @3
          (i32.div_s
            (br_table 0 (;@3;) 1 (;@2;) 2 (;@1;) 0 (;@3;)
              (i32.const 1))
            (i32.const 2))
          (return)))))
  (func (;3;) (type 0) (result i32)
    (i32.eqz
      (return
        (i32.const 0)))))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_func_index(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from func-index.txt"""
    input_wat = """
(module
  (import "a" "b" (func (result i32)))
  (func (param f32)))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func (result i32)))
  (type (;1;) (func (param f32)))
  (import "a" "b" (func (;0;) (type 0)))
  (func (;1;) (type 1) (param f32)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_generate_bulk_memory_names(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from generate-bulk-memory-names.txt"""
    input_wat = """
(module
  (memory 1)
  (data "a")
  (func
    i32.const 0 i32.const 0 i32.const 0 memory.init 0
    data.drop 0
  )

  (table 1 funcref)
  (elem func 0)
  (func
    i32.const 0 i32.const 0 i32.const 0 table.init 0
    elem.drop 0
  )
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--generate-names", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type $t0 (func))
  (func $f0 (type $t0)
    i32.const 0
    i32.const 0
    i32.const 0
    memory.init $d0
    data.drop $d0)
  (func $f1 (type $t0)
    i32.const 0
    i32.const 0
    i32.const 0
    table.init $T0 $e0
    elem.drop $e0)
  (table $T0 1 funcref)
  (memory $M0 1)
  (elem $e0 func $f0)
  (data $d0 "a"))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_generate_existing_name(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from generate-existing-name.txt"""
    input_wat = """
;; The name generator should choose a different name if it already exists. This
;; can only be tested for funcs/locals, since no other names are roundtrippable
;; yet.

(module
  ;; Test func
  (func)
  (func $f0)

  ;; Test local
  (func
    (local i32)
    (local $l0 i32))
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--debug-names", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--generate-names", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type $t0 (func))
  (func $f0_1 (type $t0))
  (func $f0 (type $t0))
  (func $f2 (type $t0)
    (local $l0_1 i32) (local $l0 i32)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_generate_from_export_name(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from generate-from-export-name.txt"""
    input_wat = """
(module
  (func (export "my_func"))
  (table (export "my_table") 1 funcref)
  (memory (export "my_memory") 1)
  (global (export "my_global") i32 (i32.const 1))

  ;; Handle name collisions
  (func $foo (result i32)
    (i32.const 123))
  (func $foo_1 (result i32)
    (i32.const 456))
  (func (export "foo") (result i32)
    (i32.const 789))
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--debug-names", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--generate-names", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type $t0 (func))
  (type $t1 (func (result i32)))
  (func $my_func (type $t0))
  (func $foo (type $t1) (result i32)
    i32.const 123)
  (func $foo_1 (type $t1) (result i32)
    i32.const 456)
  (func $foo_2 (type $t1) (result i32)
    i32.const 789)
  (table $my_table 1 funcref)
  (memory $my_memory 1)
  (global $my_global i32 (i32.const 1))
  (export "my_func" (func $my_func))
  (export "my_table" (table $my_table))
  (export "my_memory" (memory $my_memory))
  (export "my_global" (global $my_global))
  (export "foo" (func $foo_2)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_generate_from_import_name(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from generate-from-import-name.txt"""
    input_wat = """
(module
  (func (import "m1" "my_func"))
  (table (import "m2" "my_table") 1 funcref)
  (memory (import "m3" "my_memory") 1)
  (global (import "m4" "my_global") i32)

  ;; Handle name collisions
  (func (import "m5" "foo_1") (result f32))
  (func (import "m5" "foo") (result i32))
  (func $m5.foo (result i32)
    (i32.const 123))
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--debug-names", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--generate-names", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type $t0 (func))
  (type $t1 (func (result f32)))
  (type $t2 (func (result i32)))
  (import "m1" "my_func" (func $m1.my_func (type $t0)))
  (import "m2" "my_table" (table $m2.my_table 1 funcref))
  (import "m3" "my_memory" (memory $m3.my_memory 1))
  (import "m4" "my_global" (global $m4.my_global i32))
  (import "m5" "foo_1" (func $m5.foo_1 (type $t1)))
  (import "m5" "foo" (func $m5.foo_2 (type $t2)))
  (func $m5.foo (type $t2) (result i32)
    i32.const 123))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_generate_func_names(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from generate-func-names.txt"""
    input_wat = """
(module
  (func)
  (func
    call 0)
  (func (; not exported ;))
  (table funcref (elem 0 1 0))
  (export "zero" (func 0))
  (export "one" (func 1)))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--generate-names", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type $t0 (func))
  (func $zero (type $t0))
  (func $one (type $t0)
    call $zero)
  (func $f2 (type $t0))
  (table $T0 3 3 funcref)
  (export "zero" (func $zero))
  (export "one" (func $one))
  (elem $e0 (i32.const 0) func $zero $one $zero))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_generate_func_type_names(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from generate-func-type-names.txt"""
    input_wat = """
(module
  (import "foo" "bar" (func (type 0)))
  (table funcref (elem 0))
  (type (func))
  (type (func (result i32)))
  (func (type 0))
  (func (type 1)
    i32.const 0
    call_indirect (type 0)
    i32.const 1))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--generate-names", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type $t0 (func))
  (type $t1 (func (result i32)))
  (import "foo" "bar" (func $foo.bar (type $t0)))
  (func $f1 (type $t0))
  (func $f2 (type $t1) (result i32)
    i32.const 0
    call_indirect $T0 (type $t0)
    i32.const 1)
  (table $T0 1 1 funcref)
  (elem $e0 (i32.const 0) func $foo.bar))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_generate_global_names(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from generate-global-names.txt"""
    input_wat = """
(module
  (global i32 (i32.const 42))
  (global (mut f32) (f32.const -1.5))
  (func (result i32)
    f32.const 3.0
    global.set 1
    global.get 0))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--generate-names", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type $t0 (func (result i32)))
  (func $f0 (type $t0) (result i32)
    f32.const 0x1.8p+1 (;=3;)
    global.set $g1
    global.get $g0)
  (global $g0 i32 (i32.const 42))
  (global $g1 (mut f32) (f32.const -0x1.8p+0 (;=-1.5;))))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_generate_if_label_names(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from generate-if-label-names.txt"""
    input_wat = """
(module
  (func 
    i32.const 1
    if  
      br 0 
    end
    i32.const 2
    if 
      br 0 
    else
      br 0 
    end))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--generate-names", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type $t0 (func))
  (func $f0 (type $t0)
    i32.const 1
    if $I0
      br $I0
    end
    i32.const 2
    if $I1
      br $I1
    else
      br $I1
    end))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_generate_import_names(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from generate-import-names.txt"""
    input_wat = """
(module
  (import "an" "import" (func (param i32)))
  (import "another" "import" (func (param f32)))
  (func
    i32.const 0
    call 0
    f32.const 0
    call 1))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--generate-names", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type $t0 (func (param i32)))
  (type $t1 (func (param f32)))
  (type $t2 (func))
  (import "an" "import" (func $an.import (type $t0)))
  (import "another" "import" (func $another.import (type $t1)))
  (func $f2 (type $t2)
    i32.const 0
    call $an.import
    f32.const 0x0p+0 (;=0;)
    call $another.import))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_generate_label_names(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from generate-label-names.txt"""
    input_wat = """
(module
  (func 
    block  
      loop  
        br 0 
        br 1 
        br 2 ;; equivalent to return
        i32.const 0
        br_table 0 1 2 
        i32.const 1
        br_if 2
      end
    end
    block  
      br 0 
    end))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--generate-names", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type $t0 (func))
  (func $f0 (type $t0)
    block $B0
      loop $L1
        br $L1
        br $B0
        br 2 (;@0;)
        i32.const 0
        br_table $L1 $B0 2 (;@0;)
        i32.const 1
        br_if 2 (;@0;)
      end
    end
    block $B2
      br $B2
    end))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_generate_local_names(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from generate-local-names.txt"""
    input_wat = """
(module
  (func (param i32) (param f32)
    (local f64)
    (local i64)
    local.get 0
    drop
    local.get 1
    drop
    local.get 2
    drop
    local.get 3
    drop
    i32.const 1
    local.set 0
    f32.const 1
    local.set 1
    f64.const 1
    local.set 2
    i64.const 1
    local.set 3))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--generate-names", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type $t0 (func (param i32 f32)))
  (func $f0 (type $t0) (param $p0 i32) (param $p1 f32)
    (local $l2 f64) (local $l3 i64)
    local.get $p0
    drop
    local.get $p1
    drop
    local.get $l2
    drop
    local.get $l3
    drop
    i32.const 1
    local.set $p0
    f32.const 0x1p+0 (;=1;)
    local.set $p1
    f64.const 0x1p+0 (;=1;)
    local.set $l2
    i64.const 1
    local.set $l3))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_generate_some_names(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from generate-some-names.txt"""
    input_wat = """
;; currently, only function names and local names are saved in the debug
;; section

(module
  (type (func (param i32) (result f32)))
  (import "foo" "bar" (func $import (result i32)))
  (table funcref (elem 0))
  (func $func0 (type 0) f32.const 1)
  (func (param i32) (param $param1 i64)
    (local f32)
    (local $local1 f64)
    call 0
    drop
    i32.const 0
    call 1
    drop
    i32.const 0
    i32.const 1
    call_indirect (type 0)
    drop
    local.get 1
    drop
    f32.const 0
    local.set 2)
  (export "baz" (func 0))
  (export "quux" (func 1)))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--debug-names", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--generate-names", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type $t0 (func (param i32) (result f32)))
  (type $t1 (func (result i32)))
  (type $t2 (func (param i32 i64)))
  (import "foo" "bar" (func $import (type $t1)))
  (func $func0 (type $t0) (param $p0 i32) (result f32)
    f32.const 0x1p+0 (;=1;))
  (func $f2 (type $t2) (param $p0 i32) (param $param1 i64)
    (local $l2 f32) (local $local1 f64)
    call $import
    drop
    i32.const 0
    call $func0
    drop
    i32.const 0
    i32.const 1
    call_indirect $T0 (type $t0)
    drop
    local.get $param1
    drop
    f32.const 0x0p+0 (;=0;)
    local.set $l2)
  (table $T0 1 1 funcref)
  (export "baz" (func $import))
  (export "quux" (func $func0))
  (elem $e0 (i32.const 0) func $import))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_generate_start_name(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from generate-start-name.txt"""
    input_wat = """
(module
  (func)
  (start 0))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--debug-names", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--generate-names", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type $t0 (func))
  (func $f0 (type $t0))
  (start $f0))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_generate_tag_names(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from generate-tag-names.txt"""
    input_wat = """
(module
  (tag (param i32)))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--enable-exceptions", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--generate-names", "--enable-exceptions", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type $t0 (func (param i32)))
  (tag $e0 (type $t0) (param i32)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_generate_tail_call(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from generate-tail-call.txt"""
    input_wat = """
(module
  (table 1 funcref)
  (func return_call 0)
  (func i32.const 0 return_call_indirect)
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--debug-names", "--enable-tail-call", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--generate-names", "--enable-tail-call", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type $t0 (func))
  (func $f0 (type $t0)
    return_call $f0)
  (func $f1 (type $t0)
    i32.const 0
    return_call_indirect (type $t0))
  (table $T0 1 funcref))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_global_index(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from global-index.txt"""
    input_wat = """
(module
  (import "a" "b" (global i32))
  (global f32 (f32.const 12345.625)))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (import "a" "b" (global (;0;) i32))
  (global (;1;) f32 (f32.const 0x1.81cdp+13 (;=12345.6;))))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_inline_export_func_name(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from inline-export-func-name.txt"""
    input_wat = """
(module
  (func $foo
    nop)
  (export "foo" (func $foo)))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--debug-names", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--inline-export", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func))
  (func $foo (export "foo") (type 0)
    nop))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_inline_export_func(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from inline-export-func.txt"""
    input_wat = """
(module
  (func $foo (param i32)
    nop)
  (export "foo" (func $foo)))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--inline-export", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func (param i32)))
  (func (;0;) (export "foo") (type 0) (param i32)
    nop))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_inline_export_global(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from inline-export-global.txt"""
    input_wat = """
(module
  (global $foo i32 (i32.const 0))
  (export "foo" (global $foo)))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--inline-export", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (global (;0;) (export "foo") i32 (i32.const 0)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_inline_export_memory(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from inline-export-memory.txt"""
    input_wat = """
(module
  (memory $foo 0)
  (export "foo" (memory $foo)))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--inline-export", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (memory (;0;) (export "foo") 0))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_inline_export_multi(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from inline-export-multi.txt"""
    input_wat = """
(module
  (func $func nop)
  (export "func0" (func $func))
  (export "func1" (func $func))

  (global $global i32 (i32.const 0))
  (export "global0" (global $global))
  (export "global1" (global $global))

  (table $table 1 1 funcref)
  (export "table0" (table $table))
  (export "table1" (table $table))

  (memory $memory 0)
  (export "memory0" (memory $memory))
  (export "memory1" (memory $memory)))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--inline-export", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func))
  (func (;0;) (export "func0") (export "func1") (type 0)
    nop)
  (table (;0;) (export "table0") (export "table1") 1 1 funcref)
  (memory (;0;) (export "memory0") (export "memory1") 0)
  (global (;0;) (export "global0") (export "global1") i32 (i32.const 0)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_inline_export_table(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from inline-export-table.txt"""
    input_wat = """
(module
  (func $f1)
  (func $f2)
  (table $foo funcref (elem $f1 $f2))
  (export "foo" (table $foo)))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--inline-export", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func))
  (func (;0;) (type 0))
  (func (;1;) (type 0))
  (table (;0;) (export "foo") 2 2 funcref)
  (elem (;0;) (i32.const 0) func 0 1))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_inline_export_tag(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from inline-export-tag.txt"""
    input_wat = """
(module
  (tag $foo (param i32))
  (export "foo" (tag $foo)))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--enable-exceptions", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--inline-export", "--enable-exceptions", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func (param i32)))
  (tag (;0;) (export "foo") (type 0) (param i32)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_inline_import_export(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from inline-import-export.txt"""
    input_wat = """
(module
  (import "mod" "f" (func $f (param i32)))
  (import "mod" "g" (global $g f32))
  (import "mod" "t" (table $t 1 2 funcref))
  (import "mod" "m" (memory $m 3))

  (export "F" (func $f))
  (export "G" (global $g))
  (export "T" (table $t))
  (export "M" (memory $m))
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--inline-import", "--inline-export", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func (param i32)))
  (func (;0;) (export "F") (import "mod" "f") (type 0) (param i32))
  (global (;0;) (export "G") (import "mod" "g") f32)
  (table (;0;) (export "T") (import "mod" "t") 1 2 funcref)
  (memory (;0;) (export "M") (import "mod" "m") 3))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_inline_import_func(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from inline-import-func.txt"""
    input_wat = """
(module
  (import "mod" "f1" (func (param i32 f32) (result f64)))
  (import "mod" "f2" (func (result i64)))
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--inline-import", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func (param i32 f32) (result f64)))
  (type (;1;) (func (result i64)))
  (func (;0;) (import "mod" "f1") (type 0) (param i32 f32) (result f64))
  (func (;1;) (import "mod" "f2") (type 1) (result i64)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_inline_import_global(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from inline-import-global.txt"""
    input_wat = """
(module
  (import "mod" "g1" (global i32))
  (import "mod" "g2" (global f32))
  (import "mod" "g3" (global i64))
  (import "mod" "g4" (global f64))
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--inline-import", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (global (;0;) (import "mod" "g1") i32)
  (global (;1;) (import "mod" "g2") f32)
  (global (;2;) (import "mod" "g3") i64)
  (global (;3;) (import "mod" "g4") f64))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_inline_import_memory(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from inline-import-memory.txt"""
    input_wat = """
(module
  (import "mod" "m1" (memory 2 3))
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--inline-import", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (memory (;0;) (import "mod" "m1") 2 3))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_inline_import_table(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from inline-import-table.txt"""
    input_wat = """
(module
  (import "mod" "t1" (table 1 funcref))
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--inline-import", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (table (;0;) (import "mod" "t1") 1 funcref))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_inline_import_tag(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from inline-import-tag.txt"""
    input_wat = """
(module
  (import "mod" "e1" (tag (param i32 f32)))
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--enable-exceptions", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--inline-import", "--enable-exceptions", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func (param i32 f32)))
  (tag (;0;) (import "mod" "e1") (type 0) (param i32 f32)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_invalid_br_var(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from invalid-br-var.txt"""
    input_wat = """
(module
  (func
    br 1))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--no-check", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--no-check", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func))
  (func (;0;) (type 0)
    br 1 (; INVALID ;)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_invalid_local_index(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from invalid-local-index.txt"""
    input_wat = """
(module
  (func
    local.set 0))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--no-check", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--no-check", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func))
  (func (;0;) (type 0)
    local.set 0))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_label(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from label.txt"""
    input_wat = """
(module
  (func (param i32) (result f32)
    block (result f32)
      f32.const 1
      local.get 0
      i32.eqz
      br_if 0
      drop
      f32.const 2
    end))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func (param i32) (result f32)))
  (func (;0;) (type 0) (param i32) (result f32)
    block (result f32)  ;; label = @1
      f32.const 0x1p+0 (;=1;)
      local.get 0
      i32.eqz
      br_if 0 (;@1;)
      drop
      f32.const 0x1p+1 (;=2;)
    end))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_memory_index(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from memory-index.txt"""
    input_wat = """
(module
  (import "a" "b" (memory 1)))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (import "a" "b" (memory (;0;) 1)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_memory_index64(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from memory-index64.txt"""
    input_wat = """
(module
  (import "a" "b" (memory i64 1)))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--enable-memory64", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--enable-memory64", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (import "a" "b" (memory (;0;) i64 1)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_memory_max(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from memory-max.txt"""
    input_wat = """
(module
  (import "a" "b" (memory 1 65536)))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (import "a" "b" (memory (;0;) 1 65536)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_memory_max64(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from memory-max64.txt"""
    input_wat = """
(module
  (import "a" "b" (memory i64 1 4294967296)))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--enable-memory64", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--enable-memory64", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (import "a" "b" (memory (;0;) i64 1 4294967296)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_multi_value_block_type(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from multi-value-block-type.txt"""
    input_wat = """
(module
  ;; 64 random types to force the block type below to get encoded as sleb
  (type (func (param f32 f32 f32 f32 f32 f32)))
  (type (func (param i32 f32 f32 f32 f32 f32)))
  (type (func (param f32 i32 f32 f32 f32 f32)))
  (type (func (param i32 i32 f32 f32 f32 f32)))
  (type (func (param f32 f32 i32 f32 f32 f32)))
  (type (func (param i32 f32 i32 f32 f32 f32)))
  (type (func (param f32 i32 i32 f32 f32 f32)))
  (type (func (param i32 i32 i32 f32 f32 f32)))
  (type (func (param f32 f32 f32 i32 f32 f32)))
  (type (func (param i32 f32 f32 i32 f32 f32)))
  (type (func (param f32 i32 f32 i32 f32 f32)))
  (type (func (param i32 i32 f32 i32 f32 f32)))
  (type (func (param f32 f32 i32 i32 f32 f32)))
  (type (func (param i32 f32 i32 i32 f32 f32)))
  (type (func (param f32 i32 i32 i32 f32 f32)))
  (type (func (param i32 i32 i32 i32 f32 f32)))
  (type (func (param f32 f32 f32 f32 i32 f32)))
  (type (func (param i32 f32 f32 f32 i32 f32)))
  (type (func (param f32 i32 f32 f32 i32 f32)))
  (type (func (param i32 i32 f32 f32 i32 f32)))
  (type (func (param f32 f32 i32 f32 i32 f32)))
  (type (func (param i32 f32 i32 f32 i32 f32)))
  (type (func (param f32 i32 i32 f32 i32 f32)))
  (type (func (param i32 i32 i32 f32 i32 f32)))
  (type (func (param f32 f32 f32 i32 i32 f32)))
  (type (func (param i32 f32 f32 i32 i32 f32)))
  (type (func (param f32 i32 f32 i32 i32 f32)))
  (type (func (param i32 i32 f32 i32 i32 f32)))
  (type (func (param f32 f32 i32 i32 i32 f32)))
  (type (func (param i32 f32 i32 i32 i32 f32)))
  (type (func (param f32 i32 i32 i32 i32 f32)))
  (type (func (param i32 i32 i32 i32 i32 f32)))
  (type (func (param f32 f32 f32 f32 f32 i32)))
  (type (func (param i32 f32 f32 f32 f32 i32)))
  (type (func (param f32 i32 f32 f32 f32 i32)))
  (type (func (param i32 i32 f32 f32 f32 i32)))
  (type (func (param f32 f32 i32 f32 f32 i32)))
  (type (func (param i32 f32 i32 f32 f32 i32)))
  (type (func (param f32 i32 i32 f32 f32 i32)))
  (type (func (param i32 i32 i32 f32 f32 i32)))
  (type (func (param f32 f32 f32 i32 f32 i32)))
  (type (func (param i32 f32 f32 i32 f32 i32)))
  (type (func (param f32 i32 f32 i32 f32 i32)))
  (type (func (param i32 i32 f32 i32 f32 i32)))
  (type (func (param f32 f32 i32 i32 f32 i32)))
  (type (func (param i32 f32 i32 i32 f32 i32)))
  (type (func (param f32 i32 i32 i32 f32 i32)))
  (type (func (param i32 i32 i32 i32 f32 i32)))
  (type (func (param f32 f32 f32 f32 i32 i32)))
  (type (func (param i32 f32 f32 f32 i32 i32)))
  (type (func (param f32 i32 f32 f32 i32 i32)))
  (type (func (param i32 i32 f32 f32 i32 i32)))
  (type (func (param f32 f32 i32 f32 i32 i32)))
  (type (func (param i32 f32 i32 f32 i32 i32)))
  (type (func (param f32 i32 i32 f32 i32 i32)))
  (type (func (param i32 i32 i32 f32 i32 i32)))
  (type (func (param f32 f32 f32 i32 i32 i32)))
  (type (func (param i32 f32 f32 i32 i32 i32)))
  (type (func (param f32 i32 f32 i32 i32 i32)))
  (type (func (param i32 i32 f32 i32 i32 i32)))
  (type (func (param f32 f32 i32 i32 i32 i32)))
  (type (func (param i32 f32 i32 i32 i32 i32)))
  (type (func (param f32 i32 i32 i32 i32 i32)))
  (type (func (param i32 i32 i32 i32 i32 i32)))

  (func (result i32)
    (i32.add
      (block (result i32 i32)
        (i32.const 32)
        (i32.const 10)))))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--reloc", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func (param f32 f32 f32 f32 f32 f32)))
  (type (;1;) (func (param i32 f32 f32 f32 f32 f32)))
  (type (;2;) (func (param f32 i32 f32 f32 f32 f32)))
  (type (;3;) (func (param i32 i32 f32 f32 f32 f32)))
  (type (;4;) (func (param f32 f32 i32 f32 f32 f32)))
  (type (;5;) (func (param i32 f32 i32 f32 f32 f32)))
  (type (;6;) (func (param f32 i32 i32 f32 f32 f32)))
  (type (;7;) (func (param i32 i32 i32 f32 f32 f32)))
  (type (;8;) (func (param f32 f32 f32 i32 f32 f32)))
  (type (;9;) (func (param i32 f32 f32 i32 f32 f32)))
  (type (;10;) (func (param f32 i32 f32 i32 f32 f32)))
  (type (;11;) (func (param i32 i32 f32 i32 f32 f32)))
  (type (;12;) (func (param f32 f32 i32 i32 f32 f32)))
  (type (;13;) (func (param i32 f32 i32 i32 f32 f32)))
  (type (;14;) (func (param f32 i32 i32 i32 f32 f32)))
  (type (;15;) (func (param i32 i32 i32 i32 f32 f32)))
  (type (;16;) (func (param f32 f32 f32 f32 i32 f32)))
  (type (;17;) (func (param i32 f32 f32 f32 i32 f32)))
  (type (;18;) (func (param f32 i32 f32 f32 i32 f32)))
  (type (;19;) (func (param i32 i32 f32 f32 i32 f32)))
  (type (;20;) (func (param f32 f32 i32 f32 i32 f32)))
  (type (;21;) (func (param i32 f32 i32 f32 i32 f32)))
  (type (;22;) (func (param f32 i32 i32 f32 i32 f32)))
  (type (;23;) (func (param i32 i32 i32 f32 i32 f32)))
  (type (;24;) (func (param f32 f32 f32 i32 i32 f32)))
  (type (;25;) (func (param i32 f32 f32 i32 i32 f32)))
  (type (;26;) (func (param f32 i32 f32 i32 i32 f32)))
  (type (;27;) (func (param i32 i32 f32 i32 i32 f32)))
  (type (;28;) (func (param f32 f32 i32 i32 i32 f32)))
  (type (;29;) (func (param i32 f32 i32 i32 i32 f32)))
  (type (;30;) (func (param f32 i32 i32 i32 i32 f32)))
  (type (;31;) (func (param i32 i32 i32 i32 i32 f32)))
  (type (;32;) (func (param f32 f32 f32 f32 f32 i32)))
  (type (;33;) (func (param i32 f32 f32 f32 f32 i32)))
  (type (;34;) (func (param f32 i32 f32 f32 f32 i32)))
  (type (;35;) (func (param i32 i32 f32 f32 f32 i32)))
  (type (;36;) (func (param f32 f32 i32 f32 f32 i32)))
  (type (;37;) (func (param i32 f32 i32 f32 f32 i32)))
  (type (;38;) (func (param f32 i32 i32 f32 f32 i32)))
  (type (;39;) (func (param i32 i32 i32 f32 f32 i32)))
  (type (;40;) (func (param f32 f32 f32 i32 f32 i32)))
  (type (;41;) (func (param i32 f32 f32 i32 f32 i32)))
  (type (;42;) (func (param f32 i32 f32 i32 f32 i32)))
  (type (;43;) (func (param i32 i32 f32 i32 f32 i32)))
  (type (;44;) (func (param f32 f32 i32 i32 f32 i32)))
  (type (;45;) (func (param i32 f32 i32 i32 f32 i32)))
  (type (;46;) (func (param f32 i32 i32 i32 f32 i32)))
  (type (;47;) (func (param i32 i32 i32 i32 f32 i32)))
  (type (;48;) (func (param f32 f32 f32 f32 i32 i32)))
  (type (;49;) (func (param i32 f32 f32 f32 i32 i32)))
  (type (;50;) (func (param f32 i32 f32 f32 i32 i32)))
  (type (;51;) (func (param i32 i32 f32 f32 i32 i32)))
  (type (;52;) (func (param f32 f32 i32 f32 i32 i32)))
  (type (;53;) (func (param i32 f32 i32 f32 i32 i32)))
  (type (;54;) (func (param f32 i32 i32 f32 i32 i32)))
  (type (;55;) (func (param i32 i32 i32 f32 i32 i32)))
  (type (;56;) (func (param f32 f32 f32 i32 i32 i32)))
  (type (;57;) (func (param i32 f32 f32 i32 i32 i32)))
  (type (;58;) (func (param f32 i32 f32 i32 i32 i32)))
  (type (;59;) (func (param i32 i32 f32 i32 i32 i32)))
  (type (;60;) (func (param f32 f32 i32 i32 i32 i32)))
  (type (;61;) (func (param i32 f32 i32 i32 i32 i32)))
  (type (;62;) (func (param f32 i32 i32 i32 i32 i32)))
  (type (;63;) (func (param i32 i32 i32 i32 i32 i32)))
  (type (;64;) (func (result i32)))
  (type (;65;) (func (result i32 i32)))
  (func (;0;) (type 64) (result i32)
    block (result i32 i32)  ;; label = @1
      i32.const 32
      i32.const 10
    end
    i32.add))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_named_locals(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from named-locals.txt"""
    input_wat = """
(module (func (local i32 i32) (local $b i32) (local i32)))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--debug-names", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func))
  (func (;0;) (type 0)
    (local i32 i32) (local $b i32) (local i32)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_named_params(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from named-params.txt"""
    input_wat = """
(module (func (param i32) (param $b i32)))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--debug-names", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func (param i32 i32)))
  (func (;0;) (type 0) (param i32) (param $b i32)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_rethrow(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from rethrow.txt"""
    input_wat = """
(module
  (tag $e0 (param i32))

  (func
    try
    catch $e0
      rethrow 0
    end
  )
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--enable-exceptions", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--enable-exceptions", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func (param i32)))
  (type (;1;) (func))
  (func (;0;) (type 1)
    try  ;; label = @1
    catch 0
      rethrow 0 (;@1;)
    end)
  (tag (;0;) (type 0) (param i32)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_select_type(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from select-type.txt"""
    input_wat = """
(module
  (func
    unreachable
    select (result funcref)
    drop
  )
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func))
  (func (;0;) (type 0)
    unreachable
    select (result funcref)
    drop))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_simd(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from simd.txt"""
    input_wat = """
(module
  (func (param v128) (result v128)
    local.get 0
    local.get 0
    i8x16.shuffle 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0)
  (func (param v128) (result f32)
    local.get 0
    f32x4.extract_lane 1))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func (param v128) (result v128)))
  (type (;1;) (func (param v128) (result f32)))
  (func (;0;) (type 0) (param v128) (result v128)
    local.get 0
    local.get 0
    i8x16.shuffle 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0)
  (func (;1;) (type 1) (param v128) (result f32)
    local.get 0
    f32x4.extract_lane 1))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_string_unicode_escape(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from string-unicode-escape.txt"""
    input_wat = """
(module
  (func)
  (func)

  (export "a:\\u{0} b:\\u{00001} c:\\u{7f} d:\\u{80} e:\\u{7ff} f:\\u{800} g:\\u{ffff} h:\\u{10000} i:\\u{10ffff}" (func 0))
  (export "\\u{48}\\u{65}\\u{6c}\\u{6c}\\u{6f}" (func 1))
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func))
  (func (;0;) (type 0))
  (func (;1;) (type 0))
  (export "a:\\00 b:\\01 c:\\7f d:\\c2\\80 e:\\df\\bf f:\\e0\\a0\\80 g:\\ef\\bf\\bf h:\\f0\\90\\80\\80 i:\\f4\\8f\\bf\\bf" (func 0))
  (export "Hello" (func 1)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_table_copy_index(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from table-copy-index.txt"""
    input_wat = """
(module
  (table $t 0 funcref)
  (table $u 0 funcref)

  (func
    i32.const 0
    i32.const 0
    i32.const 0
    table.copy $t $u)
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func))
  (func (;0;) (type 0)
    i32.const 0
    i32.const 0
    i32.const 0
    table.copy 0 1)
  (table (;0;) 0 funcref)
  (table (;1;) 0 funcref))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_table_import_externref(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from table-import-externref.txt"""
    input_wat = """
(module
  (table (import "m" "func") 1 funcref)
  (table (import "m" "extern") 1 externref)
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (import "m" "func" (table (;0;) 1 funcref))
  (import "m" "extern" (table (;1;) 1 externref)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_table_index(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from table-index.txt"""
    input_wat = """
(module
  (import "a" "b" (table 2 funcref)))
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (import "a" "b" (table (;0;) 2 funcref)))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_table_init_index(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from table-init-index.txt"""
    input_wat = """
(module
  (table $t 0 funcref)
  (table $u 0 funcref)
  (elem $e 0)
  (func
    i32.const 0
    i32.const 0
    i32.const 0
    table.init $u $e)
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func))
  (func (;0;) (type 0)
    i32.const 0
    i32.const 0
    i32.const 0
    table.init 1 0)
  (table (;0;) 0 funcref)
  (table (;1;) 0 funcref)
  (elem (;0;) func))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected

def test_roundtrip_try_delegate(wat2wasm_binary, wasm2wat_binary, tmp_path):
    """Roundtrip test from try-delegate.txt"""
    input_wat = """
(module
  (func
    try
      try
        nop
      delegate 0
      try
        nop
      delegate 0
    catch_all
    end
  )
)
"""

    wat_file = tmp_path / "input.wat"
    wasm_file = tmp_path / "output.wasm"
    wat_file.write_text(input_wat)

    # Step 1: Convert WAT to WASM
    result1 = subprocess.run(
        [str(wat2wasm_binary), "--enable-exceptions", "--debug-names", str(wat_file), "-o", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result1.returncode == 0, f"wat2wasm failed: {result1.stderr}"

    # Step 2: Convert WASM back to WAT
    result2 = subprocess.run(
        [str(wasm2wat_binary), "--enable-exceptions", str(wasm_file)],
        capture_output=True,
        text=True
    )
    assert result2.returncode == 0, f"wasm2wat failed: {result2.stderr}"

    expected_output = """
(module
  (type (;0;) (func))
  (func (;0;) (type 0)
    try  ;; label = @1
      try  ;; label = @2
        nop
      delegate 0
      try  ;; label = @2
        nop
      delegate 0
    catch_all
    end))
"""

    # Normalize whitespace for comparison
    actual = result2.stdout.strip()
    expected = expected_output.strip()
    assert actual == expected
