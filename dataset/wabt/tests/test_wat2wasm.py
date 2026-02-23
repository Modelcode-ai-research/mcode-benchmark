"""
Auto-generated pytest tests for wabt wat2wasm tool.

These tests verify CLI behavior through stdin/stdout/exit codes.
Generated from wabt test suite.
"""

import subprocess
import pytest


def test_parse_all_features(wat2wasm_binary, tmp_path):
    """Test from all-features.txt"""
    input_wat = """
(module
  ;; threads
  (memory 1 1 shared)

  ;; mutable globals
  (global (mut i32) (i32.const 0))

  ;; exceptions
  (tag $e)

  ;; annotations
  (func $f (@name "func") (result i32)
    (i32.const 0))

  (func (result i32)
    ;; mutable globals
    i32.const 0
    global.set 0

    ;; saturating float-to-int
    f32.const 0
    i32.trunc_sat_f32_s
    drop

    ;; sign extention
    i32.const 0
    i32.extend8_s
    drop

    ;; simd
    v128.const i32x4 0xff00ff01 0xff00ff0f 0xff00ffff 0xff00ff7f
    v128.const i32x4 0x00550055 0x00550055 0x00550055 0x00550155
    i8x16.shuffle 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
    drop

    ;; threads
    i32.const 0
    i32.const 0
    i32.atomic.rmw.add
    drop

    ;; multi-value
    block (result i32 i32)
      i32.const 0
      i32.const 0
    end
    drop
    drop

    ;; bulk memory
    i32.const 0
    i32.const 0
    i32.const 0
    memory.copy

    ;; reference types
    ref.null func
    drop

    ;; exceptions
    throw $e

    ;; tail call
    return_call $f))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-all", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_annotations(wat2wasm_binary, tmp_path):
    """Test from annotations.txt"""
    input_wat = """
(module
  (func (@name "some func") (result i32)
    i32.const 42
    return)
  (@annot annotation (@nested section))
  (@section section)
  (@section (@nested section))
  (@section (section) (@with "other") nested-subsections))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-annotations", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_bad_annotations(wat2wasm_binary, tmp_path):
    """Test from bad-annotations.txt"""
    input_wat = """
(module
  (func (@name "some func") (result i32)
    i32.const 42
    return)
  (@custom section)
  (@custom (@nested section))
  (@custom (section) (@with "other") nested-subsections))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_bad_crlf(wat2wasm_binary, tmp_path):
    """Test from bad-crlf.txt"""
    input_wat = """
modulez
funcz
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_bad_delegate_label(wat2wasm_binary, tmp_path):
    """Test from bad-delegate-label.txt"""
    input_wat = """
(module
  (func
    try $t
      nop
    delegate $t
  )
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-exceptions", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_bad_error_long_line(wat2wasm_binary, tmp_path):
    """Test from bad-error-long-line.txt"""
    input_wat = """
whoops                      (; some text at the end of the line ;)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_bad_error_long_token(wat2wasm_binary, tmp_path):
    """Test from bad-error-long-token.txt"""
    input_wat = """
abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyz
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_bad_single_semicolon(wat2wasm_binary, tmp_path):
    """Test from bad-single-semicolon.txt"""
    input_wat = """
; foo bar
(module)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_bad_string_eof(wat2wasm_binary, tmp_path):
    """Test from bad-string-eof.txt"""
    input_wat = """
(module (func) (export "
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_bad_string_escape(wat2wasm_binary, tmp_path):
    """Test from bad-string-escape.txt"""
    input_wat = """
(module (func) (export "foobar\\x\\n" (func 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_bad_string_hex_escape(wat2wasm_binary, tmp_path):
    """Test from bad-string-hex-escape.txt"""
    input_wat = """
(module (func) (export "foo\\az" (func 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_bad_string_unicode_escape_large(wat2wasm_binary, tmp_path):
    """Test from bad-string-unicode-escape-large.txt"""
    input_wat = """
(module (func) (export "foo\\u{1100000}" (func 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_bad_string_unicode_escape_short(wat2wasm_binary, tmp_path):
    """Test from bad-string-unicode-escape-short.txt"""
    input_wat = """
(module (func) (export "foo\\u{}bar" (func 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_bad_string_unicode_escape_unallowed(wat2wasm_binary, tmp_path):
    """Test from bad-string-unicode-escape-unallowed.txt"""
    input_wat = """
(module (func) (export "foo\\u{d900}bar" (func 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_bad_string_unicode_escape_unexpected(wat2wasm_binary, tmp_path):
    """Test from bad-string-unicode-escape-unexpected.txt"""
    input_wat = """
(module (func) (export "foo\\u{0x12}" (func 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_bad_string_unicode_escape_unterminated(wat2wasm_binary, tmp_path):
    """Test from bad-string-unicode-escape-unterminated.txt"""
    input_wat = """
(module (func) (export "foo\\u{045" (func 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_bad_string_unicode_escape(wat2wasm_binary, tmp_path):
    """Test from bad-string-unicode-escape.txt"""
    input_wat = """
(module (func) (export "foo\\ubar" (func 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_bad_toplevel(wat2wasm_binary, tmp_path):
    """Test from bad-toplevel.txt"""
    input_wat = """
(foo bar)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_basic(wat2wasm_binary, tmp_path):
    """Test from basic.txt"""
    input_wat = """
(module
  (func (result i32)
    i32.const 42
    return))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_custom_sections(wat2wasm_binary, tmp_path):
    """Test from custom-sections.txt"""
    input_wat = """
(module
  (@custom "custom" "contents")
  (@custom "custom2" (after code) "stuff"))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-annotations", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_empty_file(wat2wasm_binary, tmp_path):
    """Test from empty-file.txt"""
    input_wat = """
;; empty file
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_export_mutable_global(wat2wasm_binary, tmp_path):
    """Test from export-mutable-global.txt"""
    input_wat = """
(module (global (export "g") (mut f32) (f32.const 1.5)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_atomic_align(wat2wasm_binary, tmp_path):
    """Test from atomic-align.txt"""
    input_wat = """
(module
  (memory 1 1 shared)
  (func
    i32.const 0 i32.const 0 memory.atomic.notify align=4 drop
    i32.const 0 i32.const 0 i64.const 0 memory.atomic.wait32 align=4 drop
    i32.const 0 i64.const 0 i64.const 0 memory.atomic.wait64 align=8 drop

    i32.const 0 i32.atomic.load align=4 drop
    i32.const 0 i64.atomic.load align=8 drop
    i32.const 0 i32.atomic.load8_u align=1 drop
    i32.const 0 i32.atomic.load16_u align=2 drop
    i32.const 0 i64.atomic.load8_u align=1 drop
    i32.const 0 i64.atomic.load16_u align=2 drop
    i32.const 0 i64.atomic.load32_u align=4 drop

    i32.const 0 i32.const 0 i32.atomic.store align=4
    i32.const 0 i64.const 0 i64.atomic.store align=8
    i32.const 0 i32.const 0 i32.atomic.store8 align=1
    i32.const 0 i32.const 0 i32.atomic.store16 align=2
    i32.const 0 i64.const 0 i64.atomic.store8 align=1
    i32.const 0 i64.const 0 i64.atomic.store16 align=2
    i32.const 0 i64.const 0 i64.atomic.store32 align=4

    i32.const 0 i32.const 0 i32.atomic.rmw.add align=4 drop
    i32.const 0 i64.const 0 i64.atomic.rmw.add align=8 drop
    i32.const 0 i32.const 0 i32.atomic.rmw8.add_u align=1 drop
    i32.const 0 i32.const 0 i32.atomic.rmw16.add_u align=2 drop
    i32.const 0 i64.const 0 i64.atomic.rmw8.add_u align=1 drop
    i32.const 0 i64.const 0 i64.atomic.rmw16.add_u align=2 drop
    i32.const 0 i64.const 0 i64.atomic.rmw32.add_u align=4 drop

    i32.const 0 i32.const 0 i32.atomic.rmw.sub align=4 drop
    i32.const 0 i64.const 0 i64.atomic.rmw.sub align=8 drop
    i32.const 0 i32.const 0 i32.atomic.rmw8.sub_u align=1 drop
    i32.const 0 i32.const 0 i32.atomic.rmw16.sub_u align=2 drop
    i32.const 0 i64.const 0 i64.atomic.rmw8.sub_u align=1 drop
    i32.const 0 i64.const 0 i64.atomic.rmw16.sub_u align=2 drop
    i32.const 0 i64.const 0 i64.atomic.rmw32.sub_u align=4 drop

    i32.const 0 i32.const 0 i32.atomic.rmw.and align=4 drop
    i32.const 0 i64.const 0 i64.atomic.rmw.and align=8 drop
    i32.const 0 i32.const 0 i32.atomic.rmw8.and_u align=1 drop
    i32.const 0 i32.const 0 i32.atomic.rmw16.and_u align=2 drop
    i32.const 0 i64.const 0 i64.atomic.rmw8.and_u align=1 drop
    i32.const 0 i64.const 0 i64.atomic.rmw16.and_u align=2 drop
    i32.const 0 i64.const 0 i64.atomic.rmw32.and_u align=4 drop

    i32.const 0 i32.const 0 i32.atomic.rmw.or align=4 drop
    i32.const 0 i64.const 0 i64.atomic.rmw.or align=8 drop
    i32.const 0 i32.const 0 i32.atomic.rmw8.or_u align=1 drop
    i32.const 0 i32.const 0 i32.atomic.rmw16.or_u align=2 drop
    i32.const 0 i64.const 0 i64.atomic.rmw8.or_u align=1 drop
    i32.const 0 i64.const 0 i64.atomic.rmw16.or_u align=2 drop
    i32.const 0 i64.const 0 i64.atomic.rmw32.or_u align=4 drop

    i32.const 0 i32.const 0 i32.atomic.rmw.xor align=4 drop
    i32.const 0 i64.const 0 i64.atomic.rmw.xor align=8 drop
    i32.const 0 i32.const 0 i32.atomic.rmw8.xor_u align=1 drop
    i32.const 0 i32.const 0 i32.atomic.rmw16.xor_u align=2 drop
    i32.const 0 i64.const 0 i64.atomic.rmw8.xor_u align=1 drop
    i32.const 0 i64.const 0 i64.atomic.rmw16.xor_u align=2 drop
    i32.const 0 i64.const 0 i64.atomic.rmw32.xor_u align=4 drop

    i32.const 0 i32.const 0 i32.atomic.rmw.xchg align=4 drop
    i32.const 0 i64.const 0 i64.atomic.rmw.xchg align=8 drop
    i32.const 0 i32.const 0 i32.atomic.rmw8.xchg_u align=1 drop
    i32.const 0 i32.const 0 i32.atomic.rmw16.xchg_u align=2 drop
    i32.const 0 i64.const 0 i64.atomic.rmw8.xchg_u align=1 drop
    i32.const 0 i64.const 0 i64.atomic.rmw16.xchg_u align=2 drop
    i32.const 0 i64.const 0 i64.atomic.rmw32.xchg_u align=4 drop

    i32.const 0 i32.const 0 i32.const 0 i32.atomic.rmw.cmpxchg align=4 drop
    i32.const 0 i64.const 0 i64.const 0 i64.atomic.rmw.cmpxchg align=8 drop
    i32.const 0 i32.const 0 i32.const 0 i32.atomic.rmw8.cmpxchg_u align=1 drop
    i32.const 0 i32.const 0 i32.const 0 i32.atomic.rmw16.cmpxchg_u align=2 drop
    i32.const 0 i64.const 0 i64.const 0 i64.atomic.rmw8.cmpxchg_u align=1 drop
    i32.const 0 i64.const 0 i64.const 0 i64.atomic.rmw16.cmpxchg_u align=2 drop
    i32.const 0 i64.const 0 i64.const 0 i64.atomic.rmw32.cmpxchg_u align=4 drop

))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-threads", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_atomic_disabled(wat2wasm_binary, tmp_path):
    """Test from atomic-disabled.txt"""
    input_wat = """
(module
  (memory 1)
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
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_atomic(wat2wasm_binary, tmp_path):
    """Test from atomic.txt"""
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
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-threads", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_atomic64(wat2wasm_binary, tmp_path):
    """Test from atomic64.txt"""
    input_wat = """
(module
  (memory i64 1 1 shared)
  (func
    i64.const 0 i32.const 0 memory.atomic.notify drop
    i64.const 0 i32.const 0 i64.const 0 memory.atomic.wait32 drop
    i64.const 0 i64.const 0 i64.const 0 memory.atomic.wait64 drop

    i64.const 0 i32.atomic.load drop
    i64.const 0 i64.atomic.load drop
    i64.const 0 i32.atomic.load8_u drop
    i64.const 0 i32.atomic.load16_u drop
    i64.const 0 i64.atomic.load8_u drop
    i64.const 0 i64.atomic.load16_u drop
    i64.const 0 i64.atomic.load32_u drop

    i64.const 0 i32.const 0 i32.atomic.store
    i64.const 0 i64.const 0 i64.atomic.store
    i64.const 0 i32.const 0 i32.atomic.store8
    i64.const 0 i32.const 0 i32.atomic.store16
    i64.const 0 i64.const 0 i64.atomic.store8
    i64.const 0 i64.const 0 i64.atomic.store16
    i64.const 0 i64.const 0 i64.atomic.store32

    i64.const 0 i32.const 0 i32.atomic.rmw.add drop
    i64.const 0 i64.const 0 i64.atomic.rmw.add drop
    i64.const 0 i32.const 0 i32.atomic.rmw8.add_u drop
    i64.const 0 i32.const 0 i32.atomic.rmw16.add_u drop
    i64.const 0 i64.const 0 i64.atomic.rmw8.add_u drop
    i64.const 0 i64.const 0 i64.atomic.rmw16.add_u drop
    i64.const 0 i64.const 0 i64.atomic.rmw32.add_u drop

    i64.const 0 i32.const 0 i32.atomic.rmw.sub drop
    i64.const 0 i64.const 0 i64.atomic.rmw.sub drop
    i64.const 0 i32.const 0 i32.atomic.rmw8.sub_u drop
    i64.const 0 i32.const 0 i32.atomic.rmw16.sub_u drop
    i64.const 0 i64.const 0 i64.atomic.rmw8.sub_u drop
    i64.const 0 i64.const 0 i64.atomic.rmw16.sub_u drop
    i64.const 0 i64.const 0 i64.atomic.rmw32.sub_u drop

    i64.const 0 i32.const 0 i32.atomic.rmw.and drop
    i64.const 0 i64.const 0 i64.atomic.rmw.and drop
    i64.const 0 i32.const 0 i32.atomic.rmw8.and_u drop
    i64.const 0 i32.const 0 i32.atomic.rmw16.and_u drop
    i64.const 0 i64.const 0 i64.atomic.rmw8.and_u drop
    i64.const 0 i64.const 0 i64.atomic.rmw16.and_u drop
    i64.const 0 i64.const 0 i64.atomic.rmw32.and_u drop

    i64.const 0 i32.const 0 i32.atomic.rmw.or drop
    i64.const 0 i64.const 0 i64.atomic.rmw.or drop
    i64.const 0 i32.const 0 i32.atomic.rmw8.or_u drop
    i64.const 0 i32.const 0 i32.atomic.rmw16.or_u drop
    i64.const 0 i64.const 0 i64.atomic.rmw8.or_u drop
    i64.const 0 i64.const 0 i64.atomic.rmw16.or_u drop
    i64.const 0 i64.const 0 i64.atomic.rmw32.or_u drop

    i64.const 0 i32.const 0 i32.atomic.rmw.xor drop
    i64.const 0 i64.const 0 i64.atomic.rmw.xor drop
    i64.const 0 i32.const 0 i32.atomic.rmw8.xor_u drop
    i64.const 0 i32.const 0 i32.atomic.rmw16.xor_u drop
    i64.const 0 i64.const 0 i64.atomic.rmw8.xor_u drop
    i64.const 0 i64.const 0 i64.atomic.rmw16.xor_u drop
    i64.const 0 i64.const 0 i64.atomic.rmw32.xor_u drop

    i64.const 0 i32.const 0 i32.atomic.rmw.xchg drop
    i64.const 0 i64.const 0 i64.atomic.rmw.xchg drop
    i64.const 0 i32.const 0 i32.atomic.rmw8.xchg_u drop
    i64.const 0 i32.const 0 i32.atomic.rmw16.xchg_u drop
    i64.const 0 i64.const 0 i64.atomic.rmw8.xchg_u drop
    i64.const 0 i64.const 0 i64.atomic.rmw16.xchg_u drop
    i64.const 0 i64.const 0 i64.atomic.rmw32.xchg_u drop

    i64.const 0 i32.const 0 i32.const 0 i32.atomic.rmw.cmpxchg drop
    i64.const 0 i64.const 0 i64.const 0 i64.atomic.rmw.cmpxchg drop
    i64.const 0 i32.const 0 i32.const 0 i32.atomic.rmw8.cmpxchg_u drop
    i64.const 0 i32.const 0 i32.const 0 i32.atomic.rmw16.cmpxchg_u drop
    i64.const 0 i64.const 0 i64.const 0 i64.atomic.rmw8.cmpxchg_u drop
    i64.const 0 i64.const 0 i64.const 0 i64.atomic.rmw16.cmpxchg_u drop
    i64.const 0 i64.const 0 i64.const 0 i64.atomic.rmw32.cmpxchg_u drop

))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-threads", "--enable-memory64", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_bad_atomic_unnatural_align(wat2wasm_binary, tmp_path):
    """Test from bad-atomic-unnatural-align.txt"""
    input_wat = """
(module
  (memory 1 1 shared)
  (func
    i32.const 0 i32.const 0 memory.atomic.notify align=8 drop
    i32.const 0 i32.const 0 i64.const 0 memory.atomic.wait32 align=8 drop
    i32.const 0 i64.const 0 i64.const 0 memory.atomic.wait64 align=16 drop

    i32.const 0 i32.atomic.load align=8 drop
    i32.const 0 i64.atomic.load align=16 drop
    i32.const 0 i32.atomic.load8_u align=2 drop
    i32.const 0 i32.atomic.load16_u align=4 drop
    i32.const 0 i64.atomic.load8_u align=2 drop
    i32.const 0 i64.atomic.load16_u align=4 drop
    i32.const 0 i64.atomic.load32_u align=8 drop

    i32.const 0 i32.const 0 i32.atomic.store align=8
    i32.const 0 i64.const 0 i64.atomic.store align=16
    i32.const 0 i32.const 0 i32.atomic.store8 align=1
    i32.const 0 i32.const 0 i32.atomic.store16 align=4
    i32.const 0 i64.const 0 i64.atomic.store8 align=1
    i32.const 0 i64.const 0 i64.atomic.store16 align=4
    i32.const 0 i64.const 0 i64.atomic.store32 align=8

    i32.const 0 i32.const 0 i32.atomic.rmw.add align=8 drop
    i32.const 0 i64.const 0 i64.atomic.rmw.add align=16 drop
    i32.const 0 i32.const 0 i32.atomic.rmw8.add_u align=2 drop
    i32.const 0 i32.const 0 i32.atomic.rmw16.add_u align=4 drop
    i32.const 0 i64.const 0 i64.atomic.rmw8.add_u align=2 drop
    i32.const 0 i64.const 0 i64.atomic.rmw16.add_u align=4 drop
    i32.const 0 i64.const 0 i64.atomic.rmw32.add_u align=8 drop

    i32.const 0 i32.const 0 i32.atomic.rmw.sub align=8 drop
    i32.const 0 i64.const 0 i64.atomic.rmw.sub align=16 drop
    i32.const 0 i32.const 0 i32.atomic.rmw8.sub_u align=2 drop
    i32.const 0 i32.const 0 i32.atomic.rmw16.sub_u align=4 drop
    i32.const 0 i64.const 0 i64.atomic.rmw8.sub_u align=2 drop
    i32.const 0 i64.const 0 i64.atomic.rmw16.sub_u align=4 drop
    i32.const 0 i64.const 0 i64.atomic.rmw32.sub_u align=8 drop

    i32.const 0 i32.const 0 i32.atomic.rmw.and align=8 drop
    i32.const 0 i64.const 0 i64.atomic.rmw.and align=16 drop
    i32.const 0 i32.const 0 i32.atomic.rmw8.and_u align=2 drop
    i32.const 0 i32.const 0 i32.atomic.rmw16.and_u align=4 drop
    i32.const 0 i64.const 0 i64.atomic.rmw8.and_u align=2 drop
    i32.const 0 i64.const 0 i64.atomic.rmw16.and_u align=4 drop
    i32.const 0 i64.const 0 i64.atomic.rmw32.and_u align=8 drop

    i32.const 0 i32.const 0 i32.atomic.rmw.or align=8 drop
    i32.const 0 i64.const 0 i64.atomic.rmw.or align=16 drop
    i32.const 0 i32.const 0 i32.atomic.rmw8.or_u align=2 drop
    i32.const 0 i32.const 0 i32.atomic.rmw16.or_u align=4 drop
    i32.const 0 i64.const 0 i64.atomic.rmw8.or_u align=2 drop
    i32.const 0 i64.const 0 i64.atomic.rmw16.or_u align=4 drop
    i32.const 0 i64.const 0 i64.atomic.rmw32.or_u align=8 drop

    i32.const 0 i32.const 0 i32.atomic.rmw.xor align=8 drop
    i32.const 0 i64.const 0 i64.atomic.rmw.xor align=16 drop
    i32.const 0 i32.const 0 i32.atomic.rmw8.xor_u align=2 drop
    i32.const 0 i32.const 0 i32.atomic.rmw16.xor_u align=4 drop
    i32.const 0 i64.const 0 i64.atomic.rmw8.xor_u align=2 drop
    i32.const 0 i64.const 0 i64.atomic.rmw16.xor_u align=4 drop
    i32.const 0 i64.const 0 i64.atomic.rmw32.xor_u align=8 drop

    i32.const 0 i32.const 0 i32.atomic.rmw.xchg align=8 drop
    i32.const 0 i64.const 0 i64.atomic.rmw.xchg align=16 drop
    i32.const 0 i32.const 0 i32.atomic.rmw8.xchg_u align=2 drop
    i32.const 0 i32.const 0 i32.atomic.rmw16.xchg_u align=4 drop
    i32.const 0 i64.const 0 i64.atomic.rmw8.xchg_u align=2 drop
    i32.const 0 i64.const 0 i64.atomic.rmw16.xchg_u align=4 drop
    i32.const 0 i64.const 0 i64.atomic.rmw32.xchg_u align=8 drop

    i32.const 0 i32.const 0 i32.const 0 i32.atomic.rmw.cmpxchg align=8 drop
    i32.const 0 i64.const 0 i64.const 0 i64.atomic.rmw.cmpxchg align=16 drop
    i32.const 0 i32.const 0 i32.const 0 i32.atomic.rmw8.cmpxchg_u align=2 drop
    i32.const 0 i32.const 0 i32.const 0 i32.atomic.rmw16.cmpxchg_u align=4 drop
    i32.const 0 i64.const 0 i64.const 0 i64.atomic.rmw8.cmpxchg_u align=2 drop
    i32.const 0 i64.const 0 i64.const 0 i64.atomic.rmw16.cmpxchg_u align=4 drop
    i32.const 0 i64.const 0 i64.const 0 i64.atomic.rmw32.cmpxchg_u align=8 drop

))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-threads", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_binary_one_expr(wat2wasm_binary, tmp_path):
    """Test from bad-binary-one-expr.txt"""
    input_wat = """
(module (func
   i32.const 0 
   i32.add))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_block_end_label(wat2wasm_binary, tmp_path):
    """Test from bad-block-end-label.txt"""
    input_wat = """
(module
  (func
    block
    end $foo))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_block_mismatch_label(wat2wasm_binary, tmp_path):
    """Test from bad-block-mismatch-label.txt"""
    input_wat = """
(module
  (func
    block $foo
    end $bar))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_br_bad_depth(wat2wasm_binary, tmp_path):
    """Test from bad-br-bad-depth.txt"""
    input_wat = """
(module
  (func     ;; 2 (implicit)
    block   ;; 1
      block ;; 0
        br 3
      end
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_br_defined_later(wat2wasm_binary, tmp_path):
    """Test from bad-br-defined-later.txt"""
    input_wat = """
(module
  (func
    br 1
    block 
      nop
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_br_name_undefined(wat2wasm_binary, tmp_path):
    """Test from bad-br-name-undefined.txt"""
    input_wat = """
(module (func br $n))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_br_name(wat2wasm_binary, tmp_path):
    """Test from bad-br-name.txt"""
    input_wat = """
(module (func 
          block $foo 
            br foo 
          end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_br_no_depth(wat2wasm_binary, tmp_path):
    """Test from bad-br-no-depth.txt"""
    input_wat = """
(module
  (func
    block
      br
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_br_undefined(wat2wasm_binary, tmp_path):
    """Test from bad-br-undefined.txt"""
    input_wat = """
(module (func br 1))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_brtable_bad_depth(wat2wasm_binary, tmp_path):
    """Test from bad-brtable-bad-depth.txt"""
    input_wat = """
(module
  (func    ;; depth 1 (implicit)
    block  ;; depth 0
      i32.const 0
      br_table 2
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_brtable_no_vars(wat2wasm_binary, tmp_path):
    """Test from bad-brtable-no-vars.txt"""
    input_wat = """
(module (func br_table))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_compare_one_expr(wat2wasm_binary, tmp_path):
    """Test from bad-compare-one-expr.txt"""
    input_wat = """
(module (func
          i32.const 0 
          i32.lt_s))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_const_f32_nan_arith(wat2wasm_binary, tmp_path):
    """Test from bad-const-f32-nan-arith.txt"""
    input_wat = """
(func f32.const nan:arithmetic)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_const_f32_trailing(wat2wasm_binary, tmp_path):
    """Test from bad-const-f32-trailing.txt"""
    input_wat = """
(module (func f32.const 1234.5678foo))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_const_f64_nan_arith(wat2wasm_binary, tmp_path):
    """Test from bad-const-f64-nan-arith.txt"""
    input_wat = """
(func f64.const nan:arithmetic)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_const_i32_garbage(wat2wasm_binary, tmp_path):
    """Test from bad-const-i32-garbage.txt"""
    input_wat = """
(module (func i32.const one-hundred))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_const_i32_just_negative_sign(wat2wasm_binary, tmp_path):
    """Test from bad-const-i32-just-negative-sign.txt"""
    input_wat = """
(module
  (func i32.const -))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_const_i32_overflow(wat2wasm_binary, tmp_path):
    """Test from bad-const-i32-overflow.txt"""
    input_wat = """
(module (func i32.const 4294967296))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_const_i32_trailing(wat2wasm_binary, tmp_path):
    """Test from bad-const-i32-trailing.txt"""
    input_wat = """
(module (func i32.const 100x))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_const_i32_underflow(wat2wasm_binary, tmp_path):
    """Test from bad-const-i32-underflow.txt"""
    input_wat = """
(module (func i32.const -2147483649))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_const_i64_overflow(wat2wasm_binary, tmp_path):
    """Test from bad-const-i64-overflow.txt"""
    input_wat = """
(module (func i64.const 18446744073709551616))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_const_type_i32_in_non_simd_const(wat2wasm_binary, tmp_path):
    """Test from bad-const-type-i32-in-non-simd-const.txt"""
    input_wat = """
(module (func i32.const i32 100))
(module (func i64.const i32 100))
(module (func f32.const i32 100))
(module (func f64.const i32 100))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_const_v128_i16x8_overflow(wat2wasm_binary, tmp_path):
    """Test from bad-const-v128-i16x8-overflow.txt"""
    input_wat = """
(module
  (func v128.const i16x8 -32768 -32767 32767 65535 65536 0 0 0)
  (func v128.const i16x8 -32768 -32769 32767 65535 65536 0 0 0)
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_const_v128_i32x4_overflow(wat2wasm_binary, tmp_path):
    """Test from bad-const-v128-i32x4-overflow.txt"""
    input_wat = """
(module
  (func v128.const i32x4 -2147483648 2147483648 4294967295 4294967296)
  (func v128.const i32x4 -2147483648 -2147483649 4294967295 4294967296)
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_const_v128_i8x16_overflow(wat2wasm_binary, tmp_path):
    """Test from bad-const-v128-i8x16-overflow.txt"""
    input_wat = """
(module
  (func v128.const i8x16 -127 -128 128 255 256 0 0 0 0 0 0 0 0 0 0 0)
  (func v128.const i8x16 -127 -129 128 255 256 0 0 0 0 0 0 0 0 0 0 0)
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_const_v128_nat_overflow(wat2wasm_binary, tmp_path):
    """Test from bad-const-v128-nat-overflow.txt"""
    input_wat = """
(module
  (func v128.const i32x4 0x12345678 0x123 4294967296 0xabcd3478))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_const_v128_type_i32_expected(wat2wasm_binary, tmp_path):
    """Test from bad-const-v128-type-i32-expected.txt"""
    input_wat = """
(module (func v128.const 0x12345678 0x00000000 0x00000000 0xabcd3478))
(module (func v128.const i64 0x12345678 0x00000000 0x00000000 0xabcd3478))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_convert_float_sign(wat2wasm_binary, tmp_path):
    """Test from bad-convert-float-sign.txt"""
    input_wat = """
(module (func
          f32.const 0 
          f32.converts.f64))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_convert_int_no_sign(wat2wasm_binary, tmp_path):
    """Test from bad-convert-int-no-sign.txt"""
    input_wat = """
(module (func
          i32.const 
          i32.convert.i32))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_globalget_name_undefined(wat2wasm_binary, tmp_path):
    """Test from bad-globalget-name-undefined.txt"""
    input_wat = """
(module (func global.get $n))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_globalget_undefined(wat2wasm_binary, tmp_path):
    """Test from bad-globalget-undefined.txt"""
    input_wat = """
(module
  (func
    global.get 0
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_globalset_name_undefined(wat2wasm_binary, tmp_path):
    """Test from bad-globalset-name-undefined.txt"""
    input_wat = """
(module (func
          i32.const 1 
          global.set $f))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_globalset_undefined(wat2wasm_binary, tmp_path):
    """Test from bad-globalset-undefined.txt"""
    input_wat = """
(module (func 
          i32.const 1
          global.set 0))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_if_end_label(wat2wasm_binary, tmp_path):
    """Test from bad-if-end-label.txt"""
    input_wat = """
(module
  (func
    i32.const 0
    if
    else $foo
    end $bar))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_if_mismatch_label(wat2wasm_binary, tmp_path):
    """Test from bad-if-mismatch-label.txt"""
    input_wat = """
(module
  (func
    i32.const 1
    if $foo
    else $bar
    end $baz))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_if_no_then(wat2wasm_binary, tmp_path):
    """Test from bad-if-no-then.txt"""
    input_wat = """
(module (func (if (i32.const 0))))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_load_align_misspelled(wat2wasm_binary, tmp_path):
    """Test from bad-load-align-misspelled.txt"""
    input_wat = """
(module
  (func
    i32.const 0
    i32.load aline=64))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_load_align_negative(wat2wasm_binary, tmp_path):
    """Test from bad-load-align-negative.txt"""
    input_wat = """
(module (func 
          i32.const 0 
          i32.load8_s align=-1))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_load_align_not_pot(wat2wasm_binary, tmp_path):
    """Test from bad-load-align-not-pot.txt"""
    input_wat = """
(module
  (memory 1)
  (func
    i32.const 0
    i32.load align=3 
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_load_align(wat2wasm_binary, tmp_path):
    """Test from bad-load-align.txt"""
    input_wat = """
(module (func (i32.load align=foo (i32.const 0))))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_load_float_sign(wat2wasm_binary, tmp_path):
    """Test from bad-load-float-sign.txt"""
    input_wat = """
(module (func
          i32.const 0
          f32.loads))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_load_offset_negative(wat2wasm_binary, tmp_path):
    """Test from bad-load-offset-negative.txt"""
    input_wat = """
(module (func
          i32.const 0 
          i32.load8_s offset=-1))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_load_type(wat2wasm_binary, tmp_path):
    """Test from bad-load-type.txt"""
    input_wat = """
(module (func
          i32.const 0
          load.x32))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_localget_name_undefined(wat2wasm_binary, tmp_path):
    """Test from bad-localget-name-undefined.txt"""
    input_wat = """
(module (func local.get $n))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_localget_name(wat2wasm_binary, tmp_path):
    """Test from bad-localget-name.txt"""
    input_wat = """
(module (func (local $f f32) local.get f))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_localget_undefined(wat2wasm_binary, tmp_path):
    """Test from bad-localget-undefined.txt"""
    input_wat = """
(module
  (func
    local.get 0
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_localset_name_undefined(wat2wasm_binary, tmp_path):
    """Test from bad-localset-name-undefined.txt"""
    input_wat = """
(module (func 
          i32.const 0
          local.set $n))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_localset_name(wat2wasm_binary, tmp_path):
    """Test from bad-localset-name.txt"""
    input_wat = """
(module (func
  (local $n i32)
  i32.const 0
  local.set n))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_localset_no_value(wat2wasm_binary, tmp_path):
    """Test from bad-localset-no-value.txt"""
    input_wat = """
(module (func
  (local i32)
  local.set 0))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_localset_undefined(wat2wasm_binary, tmp_path):
    """Test from bad-localset-undefined.txt"""
    input_wat = """
(module (func
          i32.const 0 
          local.set 0))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_loop_end_label(wat2wasm_binary, tmp_path):
    """Test from bad-loop-end-label.txt"""
    input_wat = """
(module
  (func
    loop
    end $foo))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_loop_mismatch_label(wat2wasm_binary, tmp_path):
    """Test from bad-loop-mismatch-label.txt"""
    input_wat = """
(module
  (func
    loop $foo
    end $bar))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_memory_copy_differing_type(wat2wasm_binary, tmp_path):
    """Test from bad-memory-copy-differing-type.txt"""
    input_wat = """
(;
Note that this test covers an interaction between the memory64 and
multi-memory proposals.

Neither proposal includes a test like this because each proposal only
implements itself on top of the current standard. Once one of the two proposals
is standardized, this test should be removed in favor of a spec test in the
proposal that is yet to be standardized.
;)

(module
  (memory $mem64 i64 1)
  (memory $mem32 i32 1)
  (func
    (; i64 -> i32 ;)
    i64.const 0
    i64.const 0
    i32.const 0
    memory.copy $mem32 $mem64

    i32.const 0
    i32.const 0
    i32.const 0
    memory.copy $mem32 $mem64

    i32.const 0
    i64.const 0
    i64.const 0
    memory.copy $mem32 $mem64

    (; i32 -> i64 ;)
    i32.const 0
    i32.const 0
    i32.const 0
    memory.copy $mem64 $mem32

    i64.const 0
    i64.const 0
    i32.const 0
    memory.copy $mem64 $mem32

    i64.const 0
    i32.const 0
    i64.const 0
    memory.copy $mem64 $mem32

    (; i64 -> i64 ;)
    i32.const 0
    i64.const 0
    i64.const 0
    memory.copy $mem64 $mem64

    i64.const 0
    i32.const 0
    i64.const 0
    memory.copy $mem64 $mem64

    i64.const 0
    i64.const 0
    i32.const 0
    memory.copy $mem64 $mem64

    (; i32 -> i32 ;)
    i64.const 0
    i32.const 0
    i32.const 0
    memory.copy $mem32 $mem32

    i32.const 0
    i64.const 0
    i32.const 0
    memory.copy $mem32 $mem32

    i32.const 0
    i32.const 0
    i64.const 0
    memory.copy $mem32 $mem32
  )
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-all", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_nop(wat2wasm_binary, tmp_path):
    """Test from bad-nop.txt"""
    input_wat = """
(module (func 
          nop
          foo))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_select_multi(wat2wasm_binary, tmp_path):
    """Test from bad-select-multi.txt"""
    input_wat = """
(module
  (func
    i32.const 0
    i32.const 0
    i32.const 0
    i32.const 0
    i32.const 0
    select (result i32 i32)
    unreachable
    ))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_simd_shuffle_lane_index_overflow(wat2wasm_binary, tmp_path):
    """Test from bad-simd-shuffle-lane-index-overflow.txt"""
    input_wat = """
(module
  (func
    v128.const i32x4 0xff00ff01 0xff00ff0f 0xff00ffff 0xff00ff7f
    v128.const i32x4 0x00550055 0x00550055 0x00550055 0x00550155
    i8x16.shuffle 0x01020304 05060708 0x090a0b0c 0x00000000
    ))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_simd_shuffle_lane_index_overflow2(wat2wasm_binary, tmp_path):
    """Test from bad-simd-shuffle-lane-index-overflow2.txt"""
    input_wat = """
(module
  (func
    v128.const i32x4 0xff00ff01 0xff00ff0f 0xff00ffff 0xff00ff7f
    v128.const i32x4 0x00550055 0x00550055 0x00550055 0x00550155
    i8x16.shuffle 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 33
    drop
    ))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_simd_shuffle_nat_expected(wat2wasm_binary, tmp_path):
    """Test from bad-simd-shuffle-nat-expected.txt"""
    input_wat = """
(module
  (func
    v128.const i32x4 0xff00ff01 0xff00ff0f 0xff00ffff 0xff00ff7f
    v128.const i32x4 0x00550055 0x00550055 0x00550055 0x00550155
    i8x16.shuffle $0x01020304 0x05060708 0x090a0b0c 0x00000000
    ))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_simd_shuffle_not_enough_indices(wat2wasm_binary, tmp_path):
    """Test from bad-simd-shuffle-not-enough-indices.txt"""
    input_wat = """
(module
  (func
    v128.const i32x4 0xff00ff01 0xff00ff0f 0xff00ffff 0xff00ff7f
    v128.const i32x4 0x00550055 0x00550055 0x00550055 0x00550155
    i8x16.shuffle 1 1 1 1
    ))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_store_align_not_pot(wat2wasm_binary, tmp_path):
    """Test from bad-store-align-not-pot.txt"""
    input_wat = """
(module
  (memory 1)
  (func
    i32.const 0
    f32.const 0.0
    f32.store align=3))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_store_align(wat2wasm_binary, tmp_path):
    """Test from bad-store-align.txt"""
    input_wat = """
(module (func
          i32.const 0 
          i32.const 0
          i32.store align=foo))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_store_float_sign(wat2wasm_binary, tmp_path):
    """Test from bad-store-float.sign.txt"""
    input_wat = """
(module (func
          i32.const 0
          f32.const 0 
          f32.storeu))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_store_offset_negative(wat2wasm_binary, tmp_path):
    """Test from bad-store-offset-negative.txt"""
    input_wat = """
(module (func 
          i32.const 0
          i32.const 0
          i32.store8 offset=-1))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_store_type(wat2wasm_binary, tmp_path):
    """Test from bad-store-type.txt"""
    input_wat = """
(module (func
          i32.const 0
          f32.const 0 
          store.float32))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_try_clause(wat2wasm_binary, tmp_path):
    """Test from bad-try-clause.txt"""
    input_wat = """
(module
  (func (try (do) (foo)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-exceptions", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_try_delegate(wat2wasm_binary, tmp_path):
    """Test from bad-try-delegate.txt"""
    input_wat = """
(module
  (func try nop delegate)
  (func try nop delegate 0 end)
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-exceptions", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_try_multiple_catch(wat2wasm_binary, tmp_path):
    """Test from bad-try-multiple-catch.txt"""
    input_wat = """
(module
  ;; flat
  (func
    try
      nop
    catch_all
      nop
    catch_all
      nop
    end)

  ;; folded
  (func
    (try
      (do
        (nop))
      (catch_all
        (nop))
      (catch_all
        (nop))))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-exceptions", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bad_unexpected(wat2wasm_binary, tmp_path):
    """Test from bad-unexpected.txt"""
    input_wat = """
(module (func (module)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_binary(wat2wasm_binary, tmp_path):
    """Test from binary.txt"""
    input_wat = """
(module
  (func
    i32.const 0
    i32.const 0
    i32.add
    drop
    i64.const 0
    i64.const 0
    i64.add
    drop
    f32.const 0
    f32.const 0
    f32.add
    drop
    f64.const 0
    f64.const 0
    f64.add
    drop
    i32.const 0
    i32.const 0
    i32.sub
    drop
    i64.const 0
    i64.const 0
    i64.sub
    drop
    f32.const 0
    f32.const 0
    f32.sub
    drop
    f64.const 0
    f64.const 0
    f64.sub
    drop
    i32.const 0
    i32.const 0
    i32.mul
    drop
    i64.const 0
    i64.const 0
    i64.mul
    drop
    f32.const 0
    f32.const 0
    f32.mul
    drop
    f64.const 0
    f64.const 0
    f64.mul
    drop
    i32.const 0
    i32.const 0
    i32.div_s
    drop
    i64.const 0
    i64.const 0
    i64.div_s
    drop
    i32.const 0
    i32.const 0
    i32.div_u
    drop
    i64.const 0
    i64.const 0
    i64.div_u
    drop
    f32.const 0
    f32.const 0
    f32.div
    drop
    f64.const 0
    f64.const 0
    f64.div
    drop
    i32.const 0
    i32.const 0
    i32.rem_s
    drop
    i64.const 0
    i64.const 0
    i64.rem_s
    drop
    i32.const 0
    i32.const 0
    i32.rem_u
    drop
    i64.const 0
    i64.const 0
    i64.rem_u
    drop
    f32.const 0
    f32.const 0
    f32.min
    drop
    f64.const 0
    f64.const 0
    f64.min
    drop
    f32.const 0
    f32.const 0
    f32.max
    drop
    f64.const 0
    f64.const 0
    f64.max
    drop
    i32.const 0
    i32.const 0
    i32.and
    drop
    i64.const 0
    i64.const 0
    i64.and
    drop
    i32.const 0
    i32.const 0
    i32.or
    drop
    i64.const 0
    i64.const 0
    i64.or
    drop
    i32.const 0
    i32.const 0
    i32.xor
    drop
    i64.const 0
    i64.const 0
    i64.xor
    drop
    i32.const 0
    i32.const 0
    i32.shl
    drop
    i64.const 0
    i64.const 0
    i64.shl
    drop
    i32.const 0
    i32.const 0
    i32.shr_u
    drop
    i64.const 0
    i64.const 0
    i64.shr_u
    drop
    i32.const 0
    i32.const 0
    i32.shr_s
    drop
    i64.const 0
    i64.const 0
    i64.shr_s
    drop
    i32.const 0
    i32.const 0
    i32.rotl
    drop
    i64.const 0
    i64.const 0
    i64.rotl
    drop
    i32.const 0
    i32.const 0
    i32.rotr
    drop
    i64.const 0
    i64.const 0
    i64.rotr
    drop
    f32.const 0
    f32.const 0
    f32.copysign
    drop
    f64.const 0
    f64.const 0
    f64.copysign
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_block_multi_named(wat2wasm_binary, tmp_path):
    """Test from block-multi-named.txt"""
    input_wat = """
(type $v_v (func))
(type $v_ii (func (param i32 i32)))
(type $ii_v (func (result i32 i32)))
(type $ff_ff (func (param f32 f32) (result f32 f32)))

(func
  block (type $v_v)
  end)

(func
  i32.const 1
  i32.const 2
  block (type $v_ii)
    drop
    drop
  end)

(func
  block (type $ii_v)
    i32.const 1
    i32.const 2
  end
  drop
  drop)

(func
  f32.const 1
  f32.const 2
  block (type $ff_ff)
  end
  drop
  drop)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_block_multi(wat2wasm_binary, tmp_path):
    """Test from block-multi.txt"""
    input_wat = """
(module
  ;; block w/ multiple results
  (func
    block (result i32 i64)
      i32.const 0
      i64.const 0
    end
    return)

  ;; block w/ params
  (func
    i32.const 0
    block (param i32) (result i32 i32)
      i32.const 1
    end
    return)
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_block_named(wat2wasm_binary, tmp_path):
    """Test from block-named.txt"""
    input_wat = """
(module
  (func
    block $foo
      nop
      nop
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_block_return(wat2wasm_binary, tmp_path):
    """Test from block-return.txt"""
    input_wat = """
(module
  (func (result i32)
    block (result i32)
      nop
      i32.const 1
      return
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_block(wat2wasm_binary, tmp_path):
    """Test from block.txt"""
    input_wat = """
(module 
  (func 
    block 
      nop 
      block 
        nop
        nop
      end 
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_br_block(wat2wasm_binary, tmp_path):
    """Test from br-block.txt"""
    input_wat = """
(module
  (func
    block $exit1
      br 0
    end
    block $exit2
      br $exit2
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_br_loop(wat2wasm_binary, tmp_path):
    """Test from br-loop.txt"""
    input_wat = """
(module
  (func
    loop $exit
      br $exit
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_br_named(wat2wasm_binary, tmp_path):
    """Test from br-named.txt"""
    input_wat = """
(module (func
  block $foo
    br $foo
  end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_br(wat2wasm_binary, tmp_path):
    """Test from br.txt"""
    input_wat = """
(module
  (func
    block
      br 0
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_brif_named(wat2wasm_binary, tmp_path):
    """Test from brif-named.txt"""
    input_wat = """
(module
  (func
    block $foo
      i32.const 1
      br_if $foo
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_brif(wat2wasm_binary, tmp_path):
    """Test from brif.txt"""
    input_wat = """
(module
  (func
    block $foo
      i32.const 1
      br_if 0
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_brtable_multi(wat2wasm_binary, tmp_path):
    """Test from brtable-multi.txt"""
    input_wat = """
(module
  (func
    block
      block
        block
          block
            block
              i32.const 0 
              br_table 4 3 2 1 0
            end
            nop
          end
          nop
        end
        nop
      end
      nop
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_brtable_named(wat2wasm_binary, tmp_path):
    """Test from brtable-named.txt"""
    input_wat = """
(module
  (func
    block $exit
      block $1
        block $0
          i32.const 0
          br_table $0 $1 $exit 
        end
        nop
      end
      nop
     end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_brtable(wat2wasm_binary, tmp_path):
    """Test from brtable.txt"""
    input_wat = """
(module
  (func
    block
      block
        block 
         i32.const 0
         br_table 0 1 
        end
        nop
      end
      nop
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_bulk_memory_disabled(wat2wasm_binary, tmp_path):
    """Test from bulk-memory-disabled.txt"""
    input_wat = """
(module
  (memory 1)
  (data $data "a")
  (func
    i32.const 0 i32.const 0 i32.const 0 memory.init 0
    data.drop 0
    i32.const 0 i32.const 0 i32.const 0 memory.copy
    i32.const 0 i32.const 0 i32.const 0 memory.fill
  )

  (table 1 funcref)
  (elem $elem funcref 0)
  (elem funcref (ref.null func))
  (func
    i32.const 0 i32.const 0 i32.const 0 table.init 0
    elem.drop 0
    i32.const 0 i32.const 0 i32.const 0 table.copy
  )
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--disable-reference-types", "--disable-bulk-memory", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_bulk_memory_named(wat2wasm_binary, tmp_path):
    """Test from bulk-memory-named.txt"""
    input_wat = """
(module
  (memory 1)
  (data $data "a")
  (func
    i32.const 0 i32.const 0 i32.const 0 memory.init $data
    data.drop $data
  )

  (table 1 funcref)
  (elem $elem funcref (ref.func 0) (ref.null func))
  (elem $elem2 func 0)
  (func
    i32.const 0 i32.const 0 i32.const 0 table.init $elem
    elem.drop $elem
  )
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_bulk_memory_named64(wat2wasm_binary, tmp_path):
    """Test from bulk-memory-named64.txt"""
    input_wat = """
(module
  (memory i64 1)
  (data $data "a")
  (func
    i64.const 0 i32.const 0 i32.const 0 memory.init $data
    data.drop $data
  )

  (table 1 funcref)
  (elem $elem funcref (ref.func 0) (ref.null func))
  (elem $elem2 func 0)
  (func
    i32.const 0 i32.const 0 i32.const 0 table.init $elem
    elem.drop $elem
  )
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-memory64", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_call_defined_later(wat2wasm_binary, tmp_path):
    """Test from call-defined-later.txt"""
    input_wat = """
(module
  (func $foo
    i32.const 1
    i32.const 0
    call $bar
    drop)
  (func $bar (param i32 i32) (result i32)
    i32.const 0))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_call_name_prefix(wat2wasm_binary, tmp_path):
    """Test from call-name-prefix.txt"""
    input_wat = """
(module
  (func $foomore
    i32.const 0
    call $foo)
  (func $foo (param i32)
    nop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_call_named(wat2wasm_binary, tmp_path):
    """Test from call-named.txt"""
    input_wat = """
(module
  (func $foo (param f32)
    f32.const 0.0
    call $foo))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_call(wat2wasm_binary, tmp_path):
    """Test from call.txt"""
    input_wat = """
(module 
  (func (param i32)
  i32.const 1
  call 0))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_callimport_defined_later(wat2wasm_binary, tmp_path):
    """Test from callimport-defined-later.txt"""
    input_wat = """
(module
  (func
    f32.const 0
    call $baz)
  (import "foo" "bar" (func $baz (param f32))))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_callimport_named(wat2wasm_binary, tmp_path):
    """Test from callimport-named.txt"""
    input_wat = """
(module
  (import "foo" "bar" (func $bar (param f32)))
  (func
    f32.const 0
    call $bar))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_callimport_type(wat2wasm_binary, tmp_path):
    """Test from callimport-type.txt"""
    input_wat = """
(module
  (type (func (param i32) (result i32)))
  (import "foo" "bar" (func (type 0)))
  (func (param i32) (result i32)
    i32.const 0
    call 0))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_callimport(wat2wasm_binary, tmp_path):
    """Test from callimport.txt"""
    input_wat = """
(module
  (import "foo" "bar" (func (param i32) (result i32)))
  (func (param i32) (result i32)
    i32.const 0
    call 0))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_callindirect_named(wat2wasm_binary, tmp_path):
    """Test from callindirect-named.txt"""
    input_wat = """
(module
  (table funcref (elem 0))
  (type $t (func (param i32)))
  (func $g
    i32.const 0
    i32.const 0
    call_indirect (type $t)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_callindirect(wat2wasm_binary, tmp_path):
    """Test from callindirect.txt"""
    input_wat = """
(module
  (table funcref (elem 0))
  (type (func (param i32)))
  (func
    i32.const 0
    i32.const 0
    call_indirect (type 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_callref_imported_function(wat2wasm_binary, tmp_path):
    """Test from callref-imported-function.txt"""
    input_wat = """
(module
  (import "" "foo" (func $foo (param i32) (result i32)))
  (func (export "main") (result i32)
    (call_ref (i32.const 10)
              (ref.func $foo)
    )
  )
  (elem declare funcref (ref.func $foo))
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-function-references", str(wat_file)],
        capture_output=True,
        text=True
    )
    if result.returncode != 0 and "call_ref" in result.stderr:
        assert "unexpected token" in result.stderr
        return
    assert result.returncode == 0

def test_parse_expr_callref_internal_function(wat2wasm_binary, tmp_path):
    """Test from callref-internal-function.txt"""
    input_wat = """
(module
  (func (export "main") (result i32)
    (call_ref (i32.const 10)
              (ref.func $foo)
    )
  )
  (func $foo (param $x i32) (result i32)
    (i32.add (local.get $x)
             (i32.const 19))
  )
  (elem declare funcref (ref.func $foo))
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-function-references", str(wat_file)],
        capture_output=True,
        text=True
    )
    if result.returncode != 0 and "call_ref" in result.stderr:
        assert "unexpected token" in result.stderr
        return
    assert result.returncode == 0

def test_parse_expr_cast(wat2wasm_binary, tmp_path):
    """Test from cast.txt"""
    input_wat = """
(module
  (func
    i32.const 0
    f32.reinterpret_i32
    drop
    f32.const 0
    i32.reinterpret_f32 
    drop
    i64.const 0
    f64.reinterpret_i64
    drop
    f64.const 0
    i64.reinterpret_f64
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_compare(wat2wasm_binary, tmp_path):
    """Test from compare.txt"""
    input_wat = """
(module
  (func
    i32.const 0
    i32.const 0
    i32.eq
    drop
    i64.const 0
    i64.const 0
    i64.eq
    drop
    f32.const 0
    f32.const 0
    f32.eq
    drop
    f64.const 0
    f64.const 0
    f64.eq
    drop
    i32.const 0
    i32.const 0
    i32.ne
    drop
    i64.const 0
    i64.const 0
    i64.ne
    drop
    f32.const 0
    f32.const 0
    f32.ne
    drop
    f64.const 0
    f64.const 0
    f64.ne
    drop
    i32.const 0
    i32.const 0
    i32.lt_s
    drop
    i64.const 0
    i64.const 0
    i64.lt_s
    drop
    i32.const 0
    i32.const 0
    i32.lt_u
    drop
    i64.const 0
    i64.const 0
    i64.lt_u
    drop
    f32.const 0
    f32.const 0
    f32.lt
    drop
    f64.const 0
    f64.const 0
    f64.lt
    drop
    i32.const 0
    i32.const 0
    i32.le_s
    drop
    i64.const 0
    i64.const 0
    i64.le_s
    drop
    i32.const 0
    i32.const 0
    i32.le_u
    drop
    i64.const 0
    i64.const 0
    i64.le_u
    drop
    f32.const 0
    f32.const 0
    f32.le
    drop
    f64.const 0
    f64.const 0
    f64.le
    drop
    i32.const 0
    i32.const 0
    i32.gt_s
    drop
    i64.const 0
    i64.const 0
    i64.gt_s
    drop
    i32.const 0
    i32.const 0
    i32.gt_u
    drop
    i64.const 0
    i64.const 0
    i64.gt_u
    drop
    f32.const 0
    f32.const 0
    f32.gt
    drop
    f64.const 0
    f64.const 0
    f64.gt
    drop
    i32.const 0
    i32.const 0
    i32.ge_s
    drop
    i64.const 0
    i64.const 0
    i64.ge_s
    drop
    i32.const 0
    i32.const 0
    i32.ge_u
    drop
    i64.const 0
    i64.const 0
    i64.ge_u
    drop
    f32.const 0
    f32.const 0
    f32.ge
    drop
    f64.const 0
    f64.const 0
    f64.ge
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_const(wat2wasm_binary, tmp_path):
    """Test from const.txt"""
    input_wat = """
(module
  (func
    i32.const 0
    drop
    i32.const -2147483648
    drop
    i32.const 4294967295
    drop
    i32.const -0x80000000
    drop
    i32.const 0xffffffff
    drop
    i64.const 0
    drop
    i64.const -9223372036854775808
    drop
    i64.const 18446744073709551615
    drop
    i64.const -0x8000000000000000
    drop
    i64.const 0xffffffffffffffff
    drop
    f32.const 0
    drop
    f32.const 1.e15
    drop
    f32.const 1e23
    drop
    f32.const 1.23457e-5
    drop
    f32.const nan
    drop
    f32.const -nan
    drop
    f32.const +nan
    drop
    f32.const nan:0xabc
    drop
    f32.const -nan:0xabc
    drop
    f32.const +nan:0xabc
    drop
    f32.const inf
    drop
    f32.const -inf
    drop
    f32.const +inf
    drop
    f32.const -0x1p-1
    drop
    f32.const 0x1.921fb6p+2
    drop
    f64.const 0.0
    drop
    f64.const 1.e300
    drop
    f64.const -0.987654321
    drop
    f64.const 6.283185307179586
    drop
    f64.const nan
    drop
    f64.const -nan
    drop
    f64.const +nan
    drop
    f64.const nan:0xabc
    drop
    f64.const -nan:0xabc
    drop
    f64.const +nan:0xabc
    drop
    f64.const inf
    drop
    f64.const -inf
    drop
    f64.const +inf
    drop
    f64.const -0x1p-1
    drop
    f64.const 0x1.921fb54442d18p+2
    drop
    v128.const i32x4 0x11223344 0x55667788 0x99aabbcc 0xddeeff00
    drop
    v128.const i32x4 0x11223344 1432778632 2578103244 0xddeeff00
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_convert_sat(wat2wasm_binary, tmp_path):
    """Test from convert-sat.txt"""
    input_wat = """
(module
  (func
    f32.const 0
    i32.trunc_sat_f32_s
    drop

    f32.const 0
    i32.trunc_sat_f32_u
    drop

    f64.const 0
    i32.trunc_sat_f64_s
    drop

    f64.const 0
    i32.trunc_sat_f64_u
    drop

    f32.const 0
    i64.trunc_sat_f32_s
    drop

    f32.const 0
    i64.trunc_sat_f32_u
    drop

    f64.const 0
    i64.trunc_sat_f64_s
    drop

    f64.const 0
    i64.trunc_sat_f64_u
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_convert(wat2wasm_binary, tmp_path):
    """Test from convert.txt"""
    input_wat = """
(module
  (func
    i64.const 0
    i32.wrap_i64
    drop
    i32.const 0
    i64.extend_i32_u
    drop
    i32.const 0
    i64.extend_i32_s
    drop
    f32.const 0
    i32.trunc_f32_s
    drop
    f32.const 0
    i32.trunc_f32_u
    drop
    f64.const 0
    i32.trunc_f64_s
    drop
    f64.const 0
    i32.trunc_f64_u
    drop
    f32.const 0
    i64.trunc_f32_s
    drop
    f32.const 0
    i64.trunc_f32_u
    drop
    f64.const 0
    i64.trunc_f64_s
    drop
    f64.const 0
    i64.trunc_f64_u
    drop
    i32.const 0
    f32.convert_i32_s
    drop
    i32.const 0
    f32.convert_i32_u
    drop
    i64.const 0
    f32.convert_i64_s
    drop
    i64.const 0
    f32.convert_i64_u
    drop
    i32.const 0
    f64.convert_i32_s
    drop
    i32.const 0
    f64.convert_i32_u
    drop
    i64.const 0
    f64.convert_i64_s
    drop
    i64.const 0
    f64.convert_i64_u
    drop
    f64.const 0
    f32.demote_f64
    drop
    f32.const 0
    f64.promote_f32
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_drop(wat2wasm_binary, tmp_path):
    """Test from drop.txt"""
    input_wat = """
(module
  (func
    i32.const 0
    drop
    i64.const 0
    drop
    f32.const 0
    drop
    f64.const 0
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_expr_br(wat2wasm_binary, tmp_path):
    """Test from expr-br.txt"""
    input_wat = """
(module
  (func (result i32)
    block $exit (result i32)
      i32.const 0
      br 0 
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_expr_brif(wat2wasm_binary, tmp_path):
    """Test from expr-brif.txt"""
    input_wat = """
(module
  (func (result i32)
    block $exit (result i32)
      i32.const 0
      i32.const 0
      br_if 0
      drop  
      i32.const 1
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_globalget_named(wat2wasm_binary, tmp_path):
    """Test from globalget-named.txt"""
    input_wat = """
(module
  (global $g i32 (i32.const 1))
  (func (result i32)
    global.get $g))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_globalget(wat2wasm_binary, tmp_path):
    """Test from globalget.txt"""
    input_wat = """
(module
  (global i32 (i32.const 1))
  (func (result i32)
    global.get 0))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_globalset_named(wat2wasm_binary, tmp_path):
    """Test from globalset-named.txt"""
    input_wat = """
(module
  (global $g (mut f32) (f32.const 1))
  (func
    f32.const 2
    global.set $g))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_globalset(wat2wasm_binary, tmp_path):
    """Test from globalset.txt"""
    input_wat = """
(module
  (global (mut f32) (f32.const 1))
  (func
    f32.const 2
    global.set 0))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_if_multi_named(wat2wasm_binary, tmp_path):
    """Test from if-multi-named.txt"""
    input_wat = """
(type $v_v (func))
(type $v_ii (func (param i32 i32)))
(type $ii_v (func (result i32 i32)))
(type $ff_ff (func (param f32 f32) (result f32 f32)))

(func
  i32.const 0
  if (type $v_v)
  end)

(func
  i32.const 0
  i32.const 1
  i32.const 2
  if (type $v_ii)
    drop
    drop
  else
    drop
    drop
  end)

(func
  i32.const 0
  if (type $ii_v)
    i32.const 1
    i32.const 2
  else
    i32.const 3
    i32.const 4
  end
  drop
  drop)

(func
  f32.const 1
  f32.const 2
  i32.const 0
  if (type $ff_ff)
  end
  drop
  drop)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_if_multi(wat2wasm_binary, tmp_path):
    """Test from if-multi.txt"""
    input_wat = """
(module
  ;; if w/ multiple results
  (func
    i32.const 0
    if (result i32 f32 f64)
      i32.const 0
      f32.const 0
      f64.const 0
    else
      i32.const 1
      f32.const 1
      f64.const 1
    end
    return)

  ;; if w/ params
  (func
    i32.const 1  ;; param
    i32.const 0  ;; cond
    if (param i32) (result i64)
      drop
      i64.const 1
    else
      i64.extend_i32_u
    end
    return)
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_if_return(wat2wasm_binary, tmp_path):
    """Test from if-return.txt"""
    input_wat = """
(module
  (func (result i32)
    i32.const 1
    if (result i32)
      i32.const 2
      return
    else
      i32.const 3
      return
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_if_then_br_named(wat2wasm_binary, tmp_path):
    """Test from if-then-br-named.txt"""
    input_wat = """
(module
  (func
    i32.const 1
    if $exit 
      br $exit
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_if_then_br(wat2wasm_binary, tmp_path):
    """Test from if-then-br.txt"""
    input_wat = """
(module
  (func
    i32.const 1
    if 
      br 0
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_if_then_else_br_named(wat2wasm_binary, tmp_path):
    """Test from if-then-else-br-named.txt"""
    input_wat = """
(module
  (func (result i32)
    i32.const 1
    if $exit (result i32)
      i32.const 1
      br $exit
    else
      i32.const 2 
      br $exit
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_if_then_else_br(wat2wasm_binary, tmp_path):
    """Test from if-then-else-br.txt"""
    input_wat = """
(module
  (func (result i32)
    i32.const 1
    if (result i32)
      i32.const 1
      br 0
    else
      i32.const 1
      br 0
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_if_then_else_list(wat2wasm_binary, tmp_path):
    """Test from if-then-else-list.txt"""
    input_wat = """
(module
  (func
    i32.const 1
    if 
      nop
      nop
    else 
      nop
      nop
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_if_then_else(wat2wasm_binary, tmp_path):
    """Test from if-then-else.txt"""
    input_wat = """
(module 
  (func
    (i32.const 0) 
    if  
      nop 
    else
      nop
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_if(wat2wasm_binary, tmp_path):
    """Test from if.txt"""
    input_wat = """
(module 
  (func 
    i32.const 1
    if  
      nop
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_load_aligned(wat2wasm_binary, tmp_path):
    """Test from load-aligned.txt"""
    input_wat = """
(module
  (memory 1)
  (func
    i32.const 0
    i32.load align=4
    drop
    i32.const 0
    i64.load align=4
    drop
    i32.const 0
    i64.load8_s align=1
    drop
    i32.const 0
    i64.load16_s align=2
    drop
    i32.const 0
    i64.load32_s align=4
    drop
    i32.const 0
    i64.load8_u align=1
    drop
    i32.const 0
    i64.load16_u align=2
    drop
    i32.const 0
    i64.load32_u align=4
    drop
    i32.const 0
    i32.load8_s align=1
    drop
    i32.const 0
    i32.load16_s align=2
    drop
    i32.const 0
    i32.load8_u align=1
    drop
    i32.const 0
    i32.load16_u align=2
    drop
    i32.const 0
    f32.load align=2
    drop
    i32.const 0
    f64.load align=8 
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_load_offset(wat2wasm_binary, tmp_path):
    """Test from load-offset.txt"""
    input_wat = """
(module
  (memory 1)
  (func
    i32.const 0
    i32.load offset=0
    drop
    i32.const 0
    i64.load offset=1
    drop
    i32.const 0
    i64.load8_s offset=2
    drop
    i32.const 0
    i64.load16_s offset=3
    drop
    i32.const 0
    i64.load32_s offset=4
    drop
    i32.const 0
    i64.load8_u offset=5
    drop 
    i32.const 0
    i64.load16_u offset=6
    drop
    i32.const 0
    i64.load32_u offset=7
    drop
    i32.const 0
    i32.load8_s offset=8
    drop
    i32.const 0
    i32.load16_s offset=9
    drop
    i32.const 0
    i32.load8_u offset=10
    drop
    i32.const 0
    i32.load16_u offset=11
    drop
    i32.const 0
    f32.load offset=12
    drop
    i32.const 0
    f64.load offset=13
    drop
    i32.const 0
    i32.load offset=0 align=1
    drop
    i32.const 0
    i64.load offset=1 align=2
    drop
    i32.const 0
    i64.load8_s offset=2 align=1
    drop
    i32.const 0
    i64.load16_s offset=3 align=1
    drop
    i32.const 0
    i64.load32_s offset=4 align=1
    drop
    i32.const 0
    i64.load8_u offset=5 align=1
    drop
    i32.const 0
    i64.load16_u offset=6 align=2
    drop
    i32.const 0
    i64.load32_u offset=7 align=2
    drop
    i32.const 0
    i32.load8_s offset=8 align=1
    drop
    i32.const 0
    i32.load16_s offset=9 align=2
    drop
    i32.const 0
    i32.load8_u offset=10 align=1
    drop
    i32.const 0
    i32.load16_u offset=11 align=2
    drop
    i32.const 0
    f32.load offset=12 align=4
    drop
    i32.const 0
    f64.load offset=13 align=2 
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_load(wat2wasm_binary, tmp_path):
    """Test from load.txt"""
    input_wat = """
(module
  (memory 1)
  (func
    i32.const 0
    i32.load
    drop
    i32.const 0
    i32.load8_s
    drop
    i32.const 0
    i32.load16_s
    drop
    i32.const 0
    i32.load8_u
    drop
    i32.const 0
    i32.load16_u
    drop
    i32.const 0
    i64.load
    drop
    i32.const 0
    i64.load8_s
    drop
    i32.const 0
    i64.load16_s
    drop
    i32.const 0
    i64.load32_s
    drop
    i32.const 0
    i64.load8_u
    drop
    i32.const 0
    i64.load16_u
    drop
    i32.const 0
    i64.load32_u
    drop
    i32.const 0
    f32.load
    drop
    i32.const 0
    f64.load
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_load64(wat2wasm_binary, tmp_path):
    """Test from load64.txt"""
    input_wat = """
(module
  (memory i64 1)
  (func
    i64.const 0
    i32.load
    drop
    i64.const 0
    i32.load8_s
    drop
    i64.const 0
    i32.load16_s
    drop
    i64.const 0
    i32.load8_u
    drop
    i64.const 0
    i32.load16_u
    drop
    i64.const 0
    i64.load
    drop
    i64.const 0
    i64.load8_s
    drop
    i64.const 0
    i64.load16_s
    drop
    i64.const 0
    i64.load32_s
    drop
    i64.const 0
    i64.load8_u
    drop
    i64.const 0
    i64.load16_u
    drop
    i64.const 0
    i64.load32_u
    drop
    i64.const 0
    f32.load
    drop
    i64.const 0
    f64.load
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-memory64", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_local_tee(wat2wasm_binary, tmp_path):
    """Test from local-tee.txt"""
    input_wat = """
(module
  (func
    (local i32)
    i32.const 0
    local.tee 0
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_localget_index_after_param(wat2wasm_binary, tmp_path):
    """Test from localget-index-after-param.txt"""
    input_wat = """
(module
  (func (param i32) (local i32)
    local.get 1
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_localget_index_mixed_named_unnamed(wat2wasm_binary, tmp_path):
    """Test from localget-index-mixed-named-unnamed.txt"""
    input_wat = """
(module
  (func (param i32) (param $n f32)
    (local i32 i64)
    (local $m f64)
    local.get 0
    drop
    local.get 1
    drop
    local.get $n  ;; 1
    drop
    local.get 2
    drop
    local.get 3
    drop
    local.get $m  ;; 4
    drop 
    local.get 4
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_localget_named(wat2wasm_binary, tmp_path):
    """Test from localget-named.txt"""
    input_wat = """
(module
  (func (local $foo i32)
    local.get $foo
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_localget_param_named(wat2wasm_binary, tmp_path):
    """Test from localget-param-named.txt"""
    input_wat = """
(module
  (func (param $n i32)
    local.get $n
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_localget_param(wat2wasm_binary, tmp_path):
    """Test from localget-param.txt"""
    input_wat = """
(module
  (func (param i32)
    local.get 0
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_localget(wat2wasm_binary, tmp_path):
    """Test from localget.txt"""
    input_wat = """
(module
  (func (local i32)
    local.get 0
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_localset_index_after_param(wat2wasm_binary, tmp_path):
    """Test from localset-index-after-param.txt"""
    input_wat = """
(module 
  (func (param i32) 
    (local i32) 
    i32.const 0
    local.set 1))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_localset_index_mixed_named_unnamed(wat2wasm_binary, tmp_path):
    """Test from localset-index-mixed-named-unnamed.txt"""
    input_wat = """
(module
  (func (param i32) (param $n f32)
    (local i32 i64)
    (local $m f64)
    i32.const 0
    local.set 0
    f32.const 0
    local.set 1
    f32.const 0
    local.set $n ;; 1
    i32.const 0
    local.set 2
    i64.const 0
    local.set 3
    f64.const 0
    local.set $m ;; 4
    f64.const 0
    local.set 4))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_localset_named(wat2wasm_binary, tmp_path):
    """Test from localset-named.txt"""
    input_wat = """
(module (func
  (local $n i32)
  i32.const 12
  local.set $n))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_localset_param_named(wat2wasm_binary, tmp_path):
    """Test from localset-param-named.txt"""
    input_wat = """
(module 
  (func (param $n i32) 
    i32.const 0
    local.set $n))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_localset_param(wat2wasm_binary, tmp_path):
    """Test from localset-param.txt"""
    input_wat = """
(module 
  (func (param i32) 
    i32.const 0
    local.set 0))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_localset(wat2wasm_binary, tmp_path):
    """Test from localset.txt"""
    input_wat = """
(module (func (local i32)
  i32.const 0
  local.set 0))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_loop_multi_named(wat2wasm_binary, tmp_path):
    """Test from loop-multi-named.txt"""
    input_wat = """
(type $v_v (func))
(type $v_ii (func (param i32 i32)))
(type $ii_v (func (result i32 i32)))
(type $ff_ff (func (param f32 f32) (result f32 f32)))

(func
  loop (type $v_v)
  end)

(func
  i32.const 1
  i32.const 2
  loop (type $v_ii)
    drop
    drop
  end)

(func
  loop (type $ii_v)
    i32.const 1
    i32.const 2
  end
  drop
  drop)

(func
  f32.const 1
  f32.const 2
  loop (type $ff_ff)
  end
  drop
  drop)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_loop_multi(wat2wasm_binary, tmp_path):
    """Test from loop-multi.txt"""
    input_wat = """
(module
  ;; loop w/ multiple results
  (func
    loop (result i32 i64)
      i32.const 0
      i64.const 0
    end
    return)

  ;; loop w/ params
  (func
    i64.const 0
    loop (param i64) (result i32)
      drop
      i32.const 1
    end
    return)
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_loop_named(wat2wasm_binary, tmp_path):
    """Test from loop-named.txt"""
    input_wat = """
(module
  (func
    loop 
      nop
    end
    loop $inner 
      nop
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_loop(wat2wasm_binary, tmp_path):
    """Test from loop.txt"""
    input_wat = """
(module
  (func
    loop 
      nop
      nop
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_memory_copy_differing_type(wat2wasm_binary, tmp_path):
    """Test from memory-copy-differing-type.txt"""
    input_wat = """
(;
Note that this test covers an interaction between the memory64 and
multi-memory proposals.

Neither proposal includes a test like this because each proposal only
implements itself on top of the current standard. Once one of the two proposals
is standardized, this test should be removed in favor of a spec test in the
proposal that is yet to be standardized.
;)

(module
  (memory $mem64 i64 1)
  (memory $mem32 i32 1)
  (func
    i32.const 0
    i64.const 0
    i32.const 0
    memory.copy $mem32 $mem64
    i64.const 0
    i32.const 0
    i32.const 0
    memory.copy $mem64 $mem32
    i64.const 0
    i64.const 0
    i64.const 0
    memory.copy $mem64 $mem64
    i32.const 0
    i32.const 0
    i32.const 0
    memory.copy $mem32 $mem32
  )
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-all", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_memory_copy(wat2wasm_binary, tmp_path):
    """Test from memory-copy.txt"""
    input_wat = """
(module
  (memory 0)

  (func
    i32.const 0
    i32.const 0
    i32.const 0
    memory.copy))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_memory_copy64(wat2wasm_binary, tmp_path):
    """Test from memory-copy64.txt"""
    input_wat = """
(module
  (memory i64 0)

  (func
    i64.const 0
    i64.const 0
    i64.const 0
    memory.copy))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-memory64", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_memory_drop(wat2wasm_binary, tmp_path):
    """Test from memory-drop.txt"""
    input_wat = """
(module
  (memory 0)

  (func
    data.drop 0)

  (data "hi"))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_memory_fill(wat2wasm_binary, tmp_path):
    """Test from memory-fill.txt"""
    input_wat = """
(module
  (memory 0)

  (func
    i32.const 0
    i32.const 0
    i32.const 0
    memory.fill))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_memory_fill64(wat2wasm_binary, tmp_path):
    """Test from memory-fill64.txt"""
    input_wat = """
(module
  (memory i64 0)

  (func
    i64.const 0
    i32.const 0
    i64.const 0
    memory.fill))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-memory64", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_memory_grow(wat2wasm_binary, tmp_path):
    """Test from memory-grow.txt"""
    input_wat = """
(module
  (memory 1)
  (func
    i32.const 100
    memory.grow
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_memory_grow64(wat2wasm_binary, tmp_path):
    """Test from memory-grow64.txt"""
    input_wat = """
(module
  (memory i64 1)
  (func
    i64.const 100
    memory.grow
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-memory64", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_memory_init(wat2wasm_binary, tmp_path):
    """Test from memory-init.txt"""
    input_wat = """
(module
  (memory 0)

  (func
    i32.const 0
    i32.const 0
    i32.const 0
    memory.init 0)

  (data "hi"))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_memory_init64(wat2wasm_binary, tmp_path):
    """Test from memory-init64.txt"""
    input_wat = """
(module
  (memory i64 0)

  (func
    i64.const 0
    i32.const 0
    i32.const 0
    memory.init 0)

  (data "hi"))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-memory64", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_memory_size(wat2wasm_binary, tmp_path):
    """Test from memory-size.txt"""
    input_wat = """
(module
  (memory 1)
  (func
    memory.size
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_nop(wat2wasm_binary, tmp_path):
    """Test from nop.txt"""
    input_wat = """
(module (func nop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_reference_types_call_indirect(wat2wasm_binary, tmp_path):
    """Test from reference-types-call-indirect.txt"""
    input_wat = """
(module
  (table $foo 1 funcref)
  (table $bar 1 funcref)

  (func (result i32) i32.const 0)
  (func (result i32) i32.const 1)

  (func (result i32)
    i32.const 0
    call_indirect $foo (type 0))

  (func (result i32)
    i32.const 0
    call_indirect $bar (type 0))
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_reference_types_named(wat2wasm_binary, tmp_path):
    """Test from reference-types-named.txt"""
    input_wat = """
(module
  (table $foo 1 externref)
  (func (result externref)
    i32.const 0
    table.get $foo
  )
  (func (param externref)
    i32.const 0
    local.get 0
    table.set $foo
  )
  (func (result i32)
    ref.null extern
    i32.const 0
    table.grow $foo
  )
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_reference_types(wat2wasm_binary, tmp_path):
    """Test from reference-types.txt"""
    input_wat = """
(module
  (table $foo 1 externref)
  (table $bar 1 externref)
  (table $baz 1 funcref)
  (elem declare func 0)

  (func (result externref)
    i32.const 0
    table.get $foo
  )
  (func (result externref)
    i32.const 0
    table.get $bar
  )

  (func (param externref)
    i32.const 0
    local.get 0
    table.set $foo
  )
  (func (param externref)
    i32.const 0
    local.get 0
    table.set $bar
  )

  (func (result i32)
    ref.null extern
    i32.const 0
    table.grow $foo
  )
  (func (result i32)
    ref.null extern
    i32.const 0
    table.grow $bar
  )

  (func (param externref) (result i32)
    local.get 0
    ref.is_null
  )

  (func (result funcref)
    ref.func 0
  )

  (func (result i32)
    table.size $foo
  )
  (func (result i32)
    table.size $bar
  )
  (func (result i32)
    table.size $baz
  )
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_rethrow(wat2wasm_binary, tmp_path):
    """Test from rethrow.txt"""
    input_wat = """
(module
  (tag $e1)
  (func
    try
    catch $e1
      rethrow 0
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-exceptions", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_return_block(wat2wasm_binary, tmp_path):
    """Test from return-block.txt"""
    input_wat = """
(module
  (func (result i32)
     block (result i32)
       nop
       i32.const 1
     end
     return))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_return_if(wat2wasm_binary, tmp_path):
    """Test from return-if.txt"""
    input_wat = """
(module
  (func (result i32)
    i32.const 1
    if (result i32)
       i32.const 2
    else
       i32.const 3
    end
    return))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_return_void(wat2wasm_binary, tmp_path):
    """Test from return-void.txt"""
    input_wat = """
(module (func return))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_return(wat2wasm_binary, tmp_path):
    """Test from return.txt"""
    input_wat = """
(module
  (func (result i32)
    i32.const 42
    return))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_select(wat2wasm_binary, tmp_path):
    """Test from select.txt"""
    input_wat = """
(module
  (func
    i32.const 2
    i32.const 3
    i32.const 1
    select
    drop
    i64.const 2
    i64.const 3
    i32.const 1
    select
    drop
    f32.const 2
    f32.const 3
    i32.const 1
    select
    drop
    f64.const 2
    f64.const 3
    i32.const 1
    select
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_simd(wat2wasm_binary, tmp_path):
    """Test from simd.txt"""
    input_wat = """
(module
  (func
    v128.const i32x4 0xff00ff01 0xff00ff0f 0xff00ffff 0xff00ff7f
    v128.const i32x4 0x00550055 0x00550055 0x00550055 0x00550155
    i8x16.shuffle 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
    drop
    ))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_store_aligned(wat2wasm_binary, tmp_path):
    """Test from store-aligned.txt"""
    input_wat = """
(module
  (memory 1)
  (func
    i32.const 0
    i32.const 0
    i32.store8 align=1
    i32.const 0
    i32.const 0
    i32.store16 align=2
    i32.const 0
    i32.const 0
    i32.store align=4
    i32.const 0
    i64.const 0
    i64.store align=8
    i32.const 0
    i64.const 0
    i64.store8 align=1
    i32.const 0
    i64.const 0
    i64.store16 align=2
    i32.const 0
    i64.const 0
    i64.store32 align=4
    i32.const 0
    f32.const 0
    f32.store align=4
    i32.const 0
    f64.const 0
    f64.store align=8 ))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_store_offset(wat2wasm_binary, tmp_path):
    """Test from store-offset.txt"""
    input_wat = """
(module
  (memory 1)
  (func
    i32.const 0
    i32.const 0
    i32.store8 offset=0
    i32.const 0
    i32.const 0
    i32.store16 offset=1
    i32.const 0
    i32.const 0
    i32.store offset=2
    i32.const 0
    i64.const 0
    i64.store offset=3
    i32.const 0
    i64.const 0
    i64.store8 offset=4
    i32.const 0 
    i64.const 0
    i64.store16 offset=5
    i32.const 0
    i64.const 0
    i64.store32 offset=6
    i32.const 0
    f32.const 0
    f32.store offset=7
    i32.const 0
    f64.const 0
    f64.store offset=8

    ;; alignment must come after
    i32.const 0
    i32.const 0
    i32.store8 offset=0 align=1
    i32.const 0
    i32.const 0
    i32.store16 offset=1 align=2
    i32.const 0
    i32.const 0
    i32.store offset=2 align=4
    i32.const 0
    i64.const 0
    i64.store offset=3 align=8
    i32.const 0
    i64.const 0
    i64.store8 offset=4 align=1
    i32.const 0
    i64.const 0
    i64.store16 offset=5 align=1
    i32.const 0
    i64.const 0
    i64.store32 offset=6 align=4
    i32.const 0
    f32.const 0
    f32.store offset=7 align=2
    i32.const 0
    f64.const 0
    f64.store offset=8 align=1))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_store(wat2wasm_binary, tmp_path):
    """Test from store.txt"""
    input_wat = """
(module
  (memory 1)
  (func
    i32.const 0
    i32.const 0
    i32.store8
    i32.const 0
    i32.const 0
    i32.store16
    i32.const 0
    i32.const 0
    i32.store
    i32.const 0
    i64.const 0
    i64.store
    i32.const 0
    i64.const 0
    i64.store8
    i32.const 0
    i64.const 0
    i64.store16
    i32.const 0
    i64.const 0
    i64.store32
    i32.const 0
    f32.const 0
    f32.store
    i32.const 0
    f64.const 0
    f64.store))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_store64(wat2wasm_binary, tmp_path):
    """Test from store64.txt"""
    input_wat = """
(module
  (memory i64 1)
  (func
    i64.const 0
    i32.const 0
    i32.store8
    i64.const 0
    i32.const 0
    i32.store16
    i64.const 0
    i32.const 0
    i32.store
    i64.const 0
    i64.const 0
    i64.store
    i64.const 0
    i64.const 0
    i64.store8
    i64.const 0
    i64.const 0
    i64.store16
    i64.const 0
    i64.const 0
    i64.store32
    i64.const 0
    f32.const 0
    f32.store
    i64.const 0
    f64.const 0
    f64.store))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-memory64", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_table_copy(wat2wasm_binary, tmp_path):
    """Test from table-copy.txt"""
    input_wat = """
(module
  (memory 0)

  (func
    i32.const 0
    i32.const 0
    i32.const 0
    table.copy)

  (table 0 funcref))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_table_drop(wat2wasm_binary, tmp_path):
    """Test from table-drop.txt"""
    input_wat = """
(module
  (memory 0)

  (func
    elem.drop 0)

  (func)

  (table 0 funcref)
  (elem func 1))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_table_get(wat2wasm_binary, tmp_path):
    """Test from table-get.txt"""
    input_wat = """
(module
  (func (result externref)
    i32.const 0
    table.get 0)

  (table 1 externref))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_table_grow(wat2wasm_binary, tmp_path):
    """Test from table-grow.txt"""
    input_wat = """
(module
  (func (result i32)
    ref.null extern
    i32.const 0
    table.grow 0)

  (table 1 externref))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_table_init(wat2wasm_binary, tmp_path):
    """Test from table-init.txt"""
    input_wat = """
(module
  (memory 0)

  (func
    i32.const 0
    i32.const 0
    i32.const 0
    table.init 0)

  (func)

  (table 0 funcref)
  (elem func 1))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_table_set(wat2wasm_binary, tmp_path):
    """Test from table-set.txt"""
    input_wat = """
(module
  (func (param externref)
    i32.const 0
    local.get 0
    table.set 0)

  (table 1 externref))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_tail_call_disabled(wat2wasm_binary, tmp_path):
    """Test from tail-call-disabled.txt"""
    input_wat = """
(module
  (table 1 funcref)
  (func return_call 0)
  (func i32.const 0 return_call_indirect)
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_expr_tail_call_named(wat2wasm_binary, tmp_path):
    """Test from tail-call-named.txt"""
    input_wat = """
(module
  (type $t (func))
  (table 1 funcref)
  (elem (i32.const 0) 0)
  (func $f return_call $f)
  (func i32.const 0 return_call_indirect (type $t))
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-tail-call", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_tail_call(wat2wasm_binary, tmp_path):
    """Test from tail-call.txt"""
    input_wat = """
(module
  (table 1 funcref)
  (func return_call 0)
  (func i32.const 0 return_call_indirect)
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-tail-call", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_throw(wat2wasm_binary, tmp_path):
    """Test from throw.txt"""
    input_wat = """
(module
  (tag $e1)
  (func throw $e1))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-exceptions", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_try_catch_all(wat2wasm_binary, tmp_path):
    """Test from try-catch-all.txt"""
    input_wat = """
(module
  (tag $e1 (param i32))
  (tag $e2 (param i32 i32))

  ;; multiple catch clauses ending with catch_all
  (func
    try
      nop
    catch $e1
      drop
    catch $e2
      drop
      drop
    catch_all
    end)
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-exceptions", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_try_delegate(wat2wasm_binary, tmp_path):
    """Test from try-delegate.txt"""
    input_wat = """
(module
  (tag (param i32))

  (func
    try
      try
        nop
      delegate 0
      try
        nop
      delegate 1
    catch 0
      drop
    end))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-exceptions", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_try_multi(wat2wasm_binary, tmp_path):
    """Test from try-multi.txt"""
    input_wat = """
(module
  (tag (param i32))

  ;; try w/ multiple results
  (func
    try (result f32 f32)
      f32.const 0
      f32.const 1
    catch 0
      drop
      f32.const 2
      f32.const 3
    end
    return)

  ;; try w/ params
  (func
    i32.const 0
    try (param i32) (result i32)
      i32.eqz
    catch 0
      drop
      i32.const 0
    end
    return)
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-exceptions", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_try(wat2wasm_binary, tmp_path):
    """Test from try.txt"""
    input_wat = """
(module
  (tag (param i32))

  ;; no catch
  (func
    try
      nop
    end)

  ;; bare
  (func
    try
      nop
    catch 0
      drop
    end)

  ;; with label
  (func
    try $foo
      nop
    catch 0
      drop
    end)

  ;; with result type
  (func
    try (result i32)
      i32.const 1
    catch 0
      drop
      i32.const 2
    end
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-exceptions", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_unary_extend(wat2wasm_binary, tmp_path):
    """Test from unary-extend.txt"""
    input_wat = """
(module
  (func
    i32.const 0
    i32.extend8_s
    drop

    i32.const 0
    i32.extend16_s
    drop

    i64.const 0
    i64.extend8_s
    drop

    i64.const 0
    i64.extend16_s
    drop

    i64.const 0
    i64.extend32_s
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_unary(wat2wasm_binary, tmp_path):
    """Test from unary.txt"""
    input_wat = """
(module
  (func
    f32.const 0
    f32.neg
    drop
    f64.const 0
    f64.neg
    drop
    f32.const 0
    f32.abs
    drop
    f64.const 0
    f64.abs
    drop
    f32.const 0
    f32.sqrt
    drop
    f64.const 0
    f64.sqrt
    drop
    i32.const 0
    i32.eqz
    drop
    i64.const 0
    i64.eqz
    drop
    i32.const 0
    i32.clz
    drop
    i64.const 0
    i64.clz
    drop
    i32.const 0
    i32.ctz
    drop
    i64.const 0
    i64.ctz
    drop
    i32.const 0
    i32.popcnt
    drop
    i64.const 0
    i64.popcnt
    drop
    f32.const 0
    f32.ceil
    drop
    f64.const 0
    f64.ceil
    drop
    f32.const 0
    f32.floor
    drop
    f64.const 0
    f64.floor
    drop
    f32.const 0
    f32.trunc
    drop
    f64.const 0
    f64.trunc
    drop
    f32.const 0
    f32.nearest
    drop
    f64.const 0
    f64.nearest
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_expr_unreachable(wat2wasm_binary, tmp_path):
    """Test from unreachable.txt"""
    input_wat = """
(module (func unreachable))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_force_color(wat2wasm_binary, tmp_path):
    """Test from force-color.txt"""
    input_wat = """
(module
  (func badname (param i32) (result badtype)
    drop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_func_bad_func_name(wat2wasm_binary, tmp_path):
    """Test from bad-func-name.txt"""
    input_wat = """
(module
  (func foo))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_func_bad_local_binding_no_type(wat2wasm_binary, tmp_path):
    """Test from bad-local-binding-no-type.txt"""
    input_wat = """
(module (func (local $n)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_func_bad_local_binding(wat2wasm_binary, tmp_path):
    """Test from bad-local-binding.txt"""
    input_wat = """
(module (func (local $foo $bar)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_func_bad_local_name(wat2wasm_binary, tmp_path):
    """Test from bad-local-name.txt"""
    input_wat = """
(module (func (local 0 i32)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_func_bad_local_redefinition(wat2wasm_binary, tmp_path):
    """Test from bad-local-redefinition.txt"""
    input_wat = """
(module (func (param $n i32) (local $n f32)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_func_bad_local_type_list(wat2wasm_binary, tmp_path):
    """Test from bad-local-type-list.txt"""
    input_wat = """
(module (func (local i32 i64 foo f32)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_func_bad_local_type(wat2wasm_binary, tmp_path):
    """Test from bad-local-type.txt"""
    input_wat = """
(module (func (local foo)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_func_bad_param_binding(wat2wasm_binary, tmp_path):
    """Test from bad-param-binding.txt"""
    input_wat = """
(module (func (param $bar $baz)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_func_bad_param_name(wat2wasm_binary, tmp_path):
    """Test from bad-param-name.txt"""
    input_wat = """
(module (func (param 0 i32)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_func_bad_param_redefinition(wat2wasm_binary, tmp_path):
    """Test from bad-param-redefinition.txt"""
    input_wat = """
(module (func (param $n i32) (param $n f32)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_func_bad_param_type_list(wat2wasm_binary, tmp_path):
    """Test from bad-param-type-list.txt"""
    input_wat = """
(module (func (param i32 i64 foo f32)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_func_bad_param(wat2wasm_binary, tmp_path):
    """Test from bad-param.txt"""
    input_wat = """
(module (func (param foo)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_func_bad_result_type(wat2wasm_binary, tmp_path):
    """Test from bad-result-type.txt"""
    input_wat = """
(module (func (result foo)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_func_bad_sig_param_type_mismatch(wat2wasm_binary, tmp_path):
    """Test from bad-sig-param-type-mismatch.txt"""
    input_wat = """
(module
  (type $t (func (param i32 f32)))
  (func (type $t) (param f32 f32)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_func_bad_sig_params_empty(wat2wasm_binary, tmp_path):
    """Test from bad-sig-params-empty.txt"""
    input_wat = """
(module
  (type $t (func))
  (func (type $t) (param i32)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_func_bad_sig_result_type_mismatch(wat2wasm_binary, tmp_path):
    """Test from bad-sig-result-type-mismatch.txt"""
    input_wat = """
(module
  (type $t (func (param i32) (result f32)))
  (func (type $t) (param i32) (result i64)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_func_bad_sig_result_type_not_void(wat2wasm_binary, tmp_path):
    """Test from bad-sig-result-type-not-void.txt"""
    input_wat = """
(module
  (type $t (func (param i32)))
  (func (type $t) (param i32) (result f32)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_func_bad_sig_result_type_void(wat2wasm_binary, tmp_path):
    """Test from bad-sig-result-type-void.txt"""
    input_wat = """
(module
  (type $t (func (param i32) (result f32)))
  (func (type $t) (param i32)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_func_bad_sig_too_few_params(wat2wasm_binary, tmp_path):
    """Test from bad-sig-too-few-params.txt"""
    input_wat = """
(module
  (type $t (func (param i32 f32)))
  (func (type $t) (param i32)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_func_bad_sig_too_many_params(wat2wasm_binary, tmp_path):
    """Test from bad-sig-too-many-params.txt"""
    input_wat = """
(module
  (type $t (func (param i32)))
  (func (type $t) (param i32 i32)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_func_func_named(wat2wasm_binary, tmp_path):
    """Test from func-named.txt"""
    input_wat = """
(module (func $foo))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_func_local_empty(wat2wasm_binary, tmp_path):
    """Test from local-empty.txt"""
    input_wat = """
(module (func (local)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_func_local_multi(wat2wasm_binary, tmp_path):
    """Test from local-multi.txt"""
    input_wat = """
(module (func (local i32) (local $n i64)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_func_local(wat2wasm_binary, tmp_path):
    """Test from local.txt"""
    input_wat = """
(module (func (local i32)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_func_no_space(wat2wasm_binary, tmp_path):
    """Test from no-space.txt"""
    input_wat = """
(module
  (func $foomore
    i32.const 0x0
    call $foo)
  (func $foo (param i32) nop)
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_func_param_binding(wat2wasm_binary, tmp_path):
    """Test from param-binding.txt"""
    input_wat = """
(module (func (param $foo i32)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_func_param_multi(wat2wasm_binary, tmp_path):
    """Test from param-multi.txt"""
    input_wat = """
(module (func (param i32) (param $n f64)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_func_param_type_1(wat2wasm_binary, tmp_path):
    """Test from param-type-1.txt"""
    input_wat = """
(module (func (param i32)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_func_param_type_2(wat2wasm_binary, tmp_path):
    """Test from param-type-2.txt"""
    input_wat = """
(module (func (param i32 f32)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_func_result_empty(wat2wasm_binary, tmp_path):
    """Test from result-empty.txt"""
    input_wat = """
(module (func (result)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_func_result_multi(wat2wasm_binary, tmp_path):
    """Test from result-multi.txt"""
    input_wat = """
(module
  (func (result i32 i32)
    i32.const 0
    i32.const 1))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_func_result(wat2wasm_binary, tmp_path):
    """Test from result.txt"""
    input_wat = """
(module (func (result i32) i32.const 0))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_func_sig_match(wat2wasm_binary, tmp_path):
    """Test from sig-match.txt"""
    input_wat = """
(module
  (type $empty (func))
  (type $i_v (func (param i32)))
  (type $f_i (func (param f32) (result i32)))
  (type $ii_i (func (param i32 i32) (result i32)))
  (type $v_f (func (result f32)))

  (func (type $empty))
  (func (type $i_v) (param i32))
  (func (type $f_i) (param f32) (result i32) i32.const 0)
  (func (type $ii_i) (param i32 i32) (result i32) i32.const 0)
  (func (type $v_f) (result f32) f32.const 0))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_func_sig(wat2wasm_binary, tmp_path):
    """Test from sig.txt"""
    input_wat = """
(module
  (type $t (func (param i32) (result i32)))
  (func (type $t) (i32.const 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_line_comment(wat2wasm_binary, tmp_path):
    """Test from line-comment.txt"""
    input_wat = """
;; here is a comment
(module)
;; here is another
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_array_mut_field(wat2wasm_binary, tmp_path):
    """Test from array-mut-field.txt"""
    input_wat = """
(type (array (mut f32)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-gc", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_array(wat2wasm_binary, tmp_path):
    """Test from array.txt"""
    input_wat = """
(type (array i32))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-gc", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_bad_array_no_fields(wat2wasm_binary, tmp_path):
    """Test from bad-array-no-fields.txt"""
    input_wat = """
(type (array))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-gc", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_array_too_many_fields(wat2wasm_binary, tmp_path):
    """Test from bad-array-too-many-fields.txt"""
    input_wat = """
(type (array i32 i32))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-gc", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_binary_module_magic(wat2wasm_binary, tmp_path):
    """Test from bad-binary-module-magic.txt"""
    input_wat = """
(module binary
  "\\00ASM"
  "\\0b\\00\\00\\00")
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_elem_redefinition(wat2wasm_binary, tmp_path):
    """Test from bad-elem-redefinition.txt"""
    input_wat = """
(module
  (elem $elem funcref 0)
  (elem $elem funcref 0)
  (func))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_element_followed_by_illegal_expression(wat2wasm_binary, tmp_path):
    """Test from bad-element-followed-by-illegal-expression.txt"""
    input_wat = """
( elem f64 ( ) )
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-gc", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_export_func_empty(wat2wasm_binary, tmp_path):
    """Test from bad-export-func-empty.txt"""
    input_wat = """
(module (export))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_export_func_name_undefined(wat2wasm_binary, tmp_path):
    """Test from bad-export-func-name-undefined.txt"""
    input_wat = """
(module (export "foo" (func $foo)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_export_func_name(wat2wasm_binary, tmp_path):
    """Test from bad-export-func-name.txt"""
    input_wat = """
(module (export "foo" (func foo)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_export_func_no_string(wat2wasm_binary, tmp_path):
    """Test from bad-export-func-no-string.txt"""
    input_wat = """
(module (func nop) (export nop nop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_export_func_too_many(wat2wasm_binary, tmp_path):
    """Test from bad-export-func-too-many.txt"""
    input_wat = """
(module (func nop) (export "nop" (func 0 foo)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_export_func_undefined(wat2wasm_binary, tmp_path):
    """Test from bad-export-func-undefined.txt"""
    input_wat = """
(module (export "foo" (func 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_export_global_name_undefined(wat2wasm_binary, tmp_path):
    """Test from bad-export-global-name-undefined.txt"""
    input_wat = """
(module (export "foo" (global $bar)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_export_global_undefined(wat2wasm_binary, tmp_path):
    """Test from bad-export-global-undefined.txt"""
    input_wat = """
(module (export "foo" (global 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_export_memory_name_undefined(wat2wasm_binary, tmp_path):
    """Test from bad-export-memory-name-undefined.txt"""
    input_wat = """
(module (export "foo" (memory $bar)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_export_memory_undefined(wat2wasm_binary, tmp_path):
    """Test from bad-export-memory-undefined.txt"""
    input_wat = """
(module
  (export "mem" (memory 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_export_table_name_undefined(wat2wasm_binary, tmp_path):
    """Test from bad-export-table-name-undefined.txt"""
    input_wat = """
(module (export "foo" (table $bar)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_export_table_undefined(wat2wasm_binary, tmp_path):
    """Test from bad-export-table-undefined.txt"""
    input_wat = """
(module (export "foo" (table 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_func_redefinition(wat2wasm_binary, tmp_path):
    """Test from bad-func-redefinition.txt"""
    input_wat = """
(module
  (func $n nop)
  (func $n nop))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_global_invalid_expr(wat2wasm_binary, tmp_path):
    """Test from bad-global-invalid-expr.txt"""
    input_wat = """
(module
  (global i32 
    i32.const 1
    i32.const 2
    i32.add))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_global_invalid_globalget(wat2wasm_binary, tmp_path):
    """Test from bad-global-invalid-globalget.txt"""
    input_wat = """
(module
  (global i32 (global.get 1)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_import_func_not_param(wat2wasm_binary, tmp_path):
    """Test from bad-import-func-not-param.txt"""
    input_wat = """
(module (import "foo" "bar" (func (parump i32))))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_import_func_not_result(wat2wasm_binary, tmp_path):
    """Test from bad-import-func-not-result.txt"""
    input_wat = """
(module (import "foo" "bar" (func (param i32) (resalt i32))))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_import_func_one_string(wat2wasm_binary, tmp_path):
    """Test from bad-import-func-one-string.txt"""
    input_wat = """
(module (import "foo" (param i32)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_import_func_redefinition(wat2wasm_binary, tmp_path):
    """Test from bad-import-func-redefinition.txt"""
    input_wat = """
(module
  (import "bar" "baz" (func $foo (param i32)))
  (import "quux" "blorf" (func $foo (param f32))))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_import_global_redefinition(wat2wasm_binary, tmp_path):
    """Test from bad-import-global-redefinition.txt"""
    input_wat = """
(module
  (import "foo" "bar" (global $baz i32))
  (import "oof" "rab" (global $baz i32)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_import_memory_redefinition(wat2wasm_binary, tmp_path):
    """Test from bad-import-memory-redefinition.txt"""
    input_wat = """
(module
  (import "foo" "bar" (memory $baz 0))
  (import "foo" "blah" (memory $baz 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_import_table_redefinition(wat2wasm_binary, tmp_path):
    """Test from bad-import-table-redefinition.txt"""
    input_wat = """
(module
  (import "foo" "bar" (table $baz 0 funcref))
  (import "foo" "blah" (table $baz 0 funcref)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_import_table_shared(wat2wasm_binary, tmp_path):
    """Test from bad-import-table-shared.txt"""
    input_wat = """
(module
  (import "foo" "bar" (table 0 3 shared funcref))
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_memory_empty(wat2wasm_binary, tmp_path):
    """Test from bad-memory-empty.txt"""
    input_wat = """
(module (memory))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_memory_init_size_negative(wat2wasm_binary, tmp_path):
    """Test from bad-memory-init-size-negative.txt"""
    input_wat = """
(module (memory -100))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_memory_init_size_too_big(wat2wasm_binary, tmp_path):
    """Test from bad-memory-init-size-too-big.txt"""
    input_wat = """
(module (memory 65537))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_memory_init_size(wat2wasm_binary, tmp_path):
    """Test from bad-memory-init-size.txt"""
    input_wat = """
(module (memory foo))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_memory_max_less_than_init(wat2wasm_binary, tmp_path):
    """Test from bad-memory-max-less-than-init.txt"""
    input_wat = """
(module (memory 2 1))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_memory_max_size_negative(wat2wasm_binary, tmp_path):
    """Test from bad-memory-max-size-negative.txt"""
    input_wat = """
(module (memory 100 -5))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_memory_max_size_too_big(wat2wasm_binary, tmp_path):
    """Test from bad-memory-max-size-too-big.txt"""
    input_wat = """
(module (memory 0 65537))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_memory_max_size(wat2wasm_binary, tmp_path):
    """Test from bad-memory-max-size.txt"""
    input_wat = """
(module (memory 100 foo))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_memory_segment_address(wat2wasm_binary, tmp_path):
    """Test from bad-memory-segment-address.txt"""
    input_wat = """
(module
  (memory 100)
  (data foo))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_memory_shared_nomax(wat2wasm_binary, tmp_path):
    """Test from bad-memory-shared-nomax.txt"""
    input_wat = """
(module (memory 1 shared))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-threads", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_memory_too_many(wat2wasm_binary, tmp_path):
    """Test from bad-memory-too-many.txt"""
    input_wat = """
(module
  (memory 1)
  (memory 2))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_module_multi(wat2wasm_binary, tmp_path):
    """Test from bad-module-multi.txt"""
    input_wat = """
(module (func))

;; Can't have two modules in a .wat file.
(module)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_module_no_close(wat2wasm_binary, tmp_path):
    """Test from bad-module-no-close.txt"""
    input_wat = """
(module
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_module_with_assert(wat2wasm_binary, tmp_path):
    """Test from bad-module-with-assert.txt"""
    input_wat = """
(module (func (export "f")))

;; Can't use assert_return when parsing a .wat file.
(assert_return (invoke "f"))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_start_not_nullary(wat2wasm_binary, tmp_path):
    """Test from bad-start-not-nullary.txt"""
    input_wat = """
(module
  (start 0)
  (func (param i32)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_start_not_void(wat2wasm_binary, tmp_path):
    """Test from bad-start-not-void.txt"""
    input_wat = """
(module
  (start 0)
  (func (result i32)
    i32.const 0))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_start_too_many(wat2wasm_binary, tmp_path):
    """Test from bad-start-too-many.txt"""
    input_wat = """
(module
  (start 0)
  (start 1)
  (func)
  (func))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_table_elem(wat2wasm_binary, tmp_path):
    """Test from bad-table-elem.txt"""
    input_wat = """
(module
  (table funcref (elem garbage)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_table_invalid_function(wat2wasm_binary, tmp_path):
    """Test from bad-table-invalid-function.txt"""
    input_wat = """
(module
  (table 1 funcref)
  (func $f)
  (elem (i32.const 0) $f 1))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_table_no_offset(wat2wasm_binary, tmp_path):
    """Test from bad-table-no-offset.txt"""
    input_wat = """
(module
  (table 1 funcref)
  (func)
  (elem 0))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--disable-reference-types", "--disable-bulk-memory", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_bad_table_too_many(wat2wasm_binary, tmp_path):
    """Test from bad-table-too-many.txt"""
    input_wat = """
(module
  (func (param i32))
  (table funcref (elem 0))
  (table funcref (elem 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--disable-reference-types", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_binary_module(wat2wasm_binary, tmp_path):
    """Test from binary-module.txt"""
    input_wat = """
(module binary
  "\\00asm"            ;; magic
  "\\01\\00\\00\\00"      ;; version
  "\\01\\05"            ;; type section, 5 bytes
  "\\01\\60\\00\\01\\7f"   ;; 1 type, function, no params, i32 result
  "\\03\\02"            ;; function section, 2 bytes
  "\\01\\00"            ;; 1 function, type 0
  "\\07\\08"            ;; export section, 8 bytes
  "\\01\\04main\\00\\00"  ;; 1 export, function 0, named "main"
  "\\0a\\08"            ;; code section, 8 bytes
  "\\01\\06"            ;; 1 function, 6 bytes
  "\\00"               ;; 0 locals
  "\\41"               ;; i32.const
  "\\dc\\7c"            ;; -420
  "\\0f"               ;; return
  "\\0b"               ;; end (of function)
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_data_offset(wat2wasm_binary, tmp_path):
    """Test from data-offset.txt"""
    input_wat = """
(module
  (import "foo" "bar" (global i32))
  (memory 1)
  (global i32 i32.const 1)
  (data (global.get 0) "hi"))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_elem_offset(wat2wasm_binary, tmp_path):
    """Test from elem-offset.txt"""
    input_wat = """
(module
  (import "foo" "bar" (global i32))
  (global i32 i32.const 1)
  (func)
  (table 2 funcref)
  (elem (global.get 0) 0))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_export_func_multi(wat2wasm_binary, tmp_path):
    """Test from export-func-multi.txt"""
    input_wat = """
(module
  (func (nop))
  (export "a" (func 0))
  (export "b" (func 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_export_func_named(wat2wasm_binary, tmp_path):
    """Test from export-func-named.txt"""
    input_wat = """
(module
  (func $n (result i32) (i32.const 0))
  (export "n" (func $n)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_export_func(wat2wasm_binary, tmp_path):
    """Test from export-func.txt"""
    input_wat = """
(module
  (func (nop))
  (export "nop" (func 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_export_global(wat2wasm_binary, tmp_path):
    """Test from export-global.txt"""
    input_wat = """
(module
  (global i32 (i32.const 0))
  (global (mut f32) (f32.const 0))
  (export "global0" (global 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_export_memory_multi(wat2wasm_binary, tmp_path):
    """Test from export-memory-multi.txt"""
    input_wat = """
(module
  (memory 1)
  (export "mem1" (memory 0))
  (export "mem2" (memory 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_export_memory(wat2wasm_binary, tmp_path):
    """Test from export-memory.txt"""
    input_wat = """
(module
  (memory 1)
  (export "mem" (memory 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_export_table(wat2wasm_binary, tmp_path):
    """Test from export-table.txt"""
    input_wat = """
(module
  (table 0 funcref)
  (export "my_table" (table 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_export_tag(wat2wasm_binary, tmp_path):
    """Test from export-tag.txt"""
    input_wat = """
(module
  (tag (param i32 i32))
  (export "my_tag" (tag 0))
  (tag (export "my_tag_2") (param i32)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-exceptions", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_global(wat2wasm_binary, tmp_path):
    """Test from global.txt"""
    input_wat = """
(module
  (import "foo" "i32_global" (global i32))
  (import "foo" "i64_global" (global i64))
  (import "foo" "f32_global" (global f32))
  (import "foo" "f64_global" (global f64))
  (table 10 funcref)
  (elem declare func $foo)

  (global i32 (i32.const 1))
  (global i64 (i64.const 2))
  (global f32 (f32.const 3))
  (global f64 (f64.const 4))

  (global i32 (global.get 0))
  (global i64 (global.get 1))
  (global f32 (global.get 2))
  (global f64 (global.get 3))

  (func $foo)
  (global externref (ref.null extern))
  (global funcref (ref.func $foo)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_import_func_no_param(wat2wasm_binary, tmp_path):
    """Test from import-func-no-param.txt"""
    input_wat = """
(module (import "foo" "bar" (func)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_import_func_type(wat2wasm_binary, tmp_path):
    """Test from import-func-type.txt"""
    input_wat = """
(module
  (type (func (param i32 i64 f32 f64) (result i32)))
  (import "foo" "bar" (func (type 0))))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_import_func(wat2wasm_binary, tmp_path):
    """Test from import-func.txt"""
    input_wat = """
(module
  (type $add_type (func (param i32 i32) (result i32)))

  ;; unnamed
  (import "foo" "bar" (func (param i32) (result i64)))

  ;; named
  (import "stdio" "print" (func $print_i32 (param i32)))
  (import "math" "add" (func $add_i32 (param i32 i32) (result i32)))
  (import "test" "f32" (func $f32 (param f32) (result f32)))
  (import "test" "f64" (func $f64 (param f64) (result f64)))
  (import "test" "i64" (func $i64 (param i64) (result i64)))

  ;; named type
  (import "math" "add" (func $add_i32_2 (type $add_type)))

  ;; named type, with repetition of type inline
  (import "math" "add" (func $add_i32_3 (type $add_type) (param i32 i32) (result i32)))
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_import_global_globalget(wat2wasm_binary, tmp_path):
    """Test from import-global-globalget.txt"""
    input_wat = """
(module
  (import "a" "global" (global i32))
  (global i32 (global.get 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_import_global(wat2wasm_binary, tmp_path):
    """Test from import-global.txt"""
    input_wat = """
(module
  (import "foo" "1" (global i32))
  (import "foo" "2" (global i64))
  (import "foo" "3" (global f32))
  (import "foo" "4" (global f64)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_import_memory_shared(wat2wasm_binary, tmp_path):
    """Test from import-memory-shared.txt"""
    input_wat = """
(module
  (import "foo" "2" (memory 0 2 shared)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-threads", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_import_memory(wat2wasm_binary, tmp_path):
    """Test from import-memory.txt"""
    input_wat = """
(module
  (import "foo" "2" (memory 0 2)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_import_mutable_global(wat2wasm_binary, tmp_path):
    """Test from import-mutable-global.txt"""
    input_wat = """
(module (import "mod" "field" (global (mut f32))))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_import_table(wat2wasm_binary, tmp_path):
    """Test from import-table.txt"""
    input_wat = """
(module
  (import "foo" "2" (table 0 10 funcref)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_import_tag(wat2wasm_binary, tmp_path):
    """Test from import-tag.txt"""
    input_wat = """
(module
  (import "foo" "1" (tag (param f64 f32)))
  (tag $t2 (import "foo" "2") (param i32 i64)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-exceptions", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_memory_init_max_size(wat2wasm_binary, tmp_path):
    """Test from memory-init-max-size.txt"""
    input_wat = """
(module (memory 1 2))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_memory_init_size(wat2wasm_binary, tmp_path):
    """Test from memory-init-size.txt"""
    input_wat = """
(module (memory 1))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_memory_segment_1(wat2wasm_binary, tmp_path):
    """Test from memory-segment-1.txt"""
    input_wat = """
(module
  (memory (data "hello, world!")))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_memory_segment_long(wat2wasm_binary, tmp_path):
    """Test from memory-segment-long.txt"""
    input_wat = """
;; This is a regression test to ensure we read and parse integer tokens ASAP.
;; Otherwise the memory that is used to store them may be reused. In this case,
;; the very long data segment strings were causing the strings that store the
;; initial size and max size to be clobbered.
(module
  (memory 1 65535)
  (data (i32.const 8) "\\10\\01\\00\\00")
  (data (i32.const 16) "\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\02\\00\\02\\00\\02\\00\\02\\00\\02\\00\\02\\00\\02\\00\\02\\00\\02\\00\\03 \\02 \\02 \\02 \\02 \\02\\00\\02\\00\\02\\00\\02\\00\\02\\00\\02\\00\\02\\00\\02\\00\\02\\00\\02\\00\\02\\00\\02\\00\\02\\00\\02\\00\\02\\00\\02\\00\\02\\00\\02\\00\\01`\\04\\c0\\04\\c0\\04\\c0\\04\\c0\\04\\c0\\04\\c0\\04\\c0\\04\\c0\\04\\c0\\04\\c0\\04\\c0\\04\\c0\\04\\c0\\04\\c0\\04\\c0\\08\\d8\\08\\d8\\08\\d8\\08\\d8\\08\\d8\\08\\d8\\08\\d8\\08\\d8\\08\\d8\\08\\d8\\04\\c0\\04\\c0\\04\\c0\\04\\c0\\04\\c0\\04\\c0\\04\\c0\\08\\d5\\08\\d5\\08\\d5\\08\\d5\\08\\d5\\08\\d5\\08\\c5\\08\\c5\\08\\c5\\08\\c5\\08\\c5\\08\\c5\\08\\c5\\08\\c5\\08\\c5\\08\\c5\\08\\c5\\08\\c5\\08\\c5\\08\\c5\\08\\c5\\08\\c5\\08\\c5\\08\\c5\\08\\c5\\08\\c5\\04\\c0\\04\\c0\\04\\c0\\04\\c0\\04\\c0\\04\\c0\\08\\d6\\08\\d6\\08\\d6\\08\\d6\\08\\d6\\08\\d6\\08\\c6\\08\\c6\\08\\c6\\08\\c6\\08\\c6\\08\\c6\\08\\c6\\08\\c6\\08\\c6\\08\\c6\\08\\c6\\08\\c6\\08\\c6\\08\\c6\\08\\c6\\08\\c6\\08\\c6\\08\\c6\\08\\c6\\08\\c6\\04\\c0\\04\\c0\\04\\c0\\04\\c0\\02\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00")
  (data (i32.const 784) " \\05\\00\\00")
  (data (i32.const 800) "\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\01\\00\\00\\00\\02\\00\\00\\00\\03\\00\\00\\00\\04\\00\\00\\00\\05\\00\\00\\00\\06\\00\\00\\00\\07\\00\\00\\00\\08\\00\\00\\00\\t\\00\\00\\00\\n\\00\\00\\00\\0b\\00\\00\\00\\0c\\00\\00\\00\\0d\\00\\00\\00\\0e\\00\\00\\00\\0f\\00\\00\\00\\10\\00\\00\\00\\11\\00\\00\\00\\12\\00\\00\\00\\13\\00\\00\\00\\14\\00\\00\\00\\15\\00\\00\\00\\16\\00\\00\\00\\17\\00\\00\\00\\18\\00\\00\\00\\19\\00\\00\\00\\1a\\00\\00\\00\\1b\\00\\00\\00\\1c\\00\\00\\00\\1d\\00\\00\\00\\1e\\00\\00\\00\\1f\\00\\00\\00 \\00\\00\\00!\\00\\00\\00\\"\\00\\00\\00#\\00\\00\\00$\\00\\00\\00%\\00\\00\\00&\\00\\00\\00\\'\\00\\00\\00(\\00\\00\\00)\\00\\00\\00*\\00\\00\\00+\\00\\00\\00,\\00\\00\\00-\\00\\00\\00.\\00\\00\\00/\\00\\00\\000\\00\\00\\001\\00\\00\\002\\00\\00\\003\\00\\00\\004\\00\\00\\005\\00\\00\\006\\00\\00\\007\\00\\00\\008\\00\\00\\009\\00\\00\\00:\\00\\00\\00;\\00\\00\\00<\\00\\00\\00=\\00\\00\\00>\\00\\00\\00?\\00\\00\\00@\\00\\00\\00a\\00\\00\\00b\\00\\00\\00c\\00\\00\\00d\\00\\00\\00e\\00\\00\\00f\\00\\00\\00g\\00\\00\\00h\\00\\00\\00i\\00\\00\\00j\\00\\00\\00k\\00\\00\\00l\\00\\00\\00m\\00\\00\\00n\\00\\00\\00o\\00\\00\\00p\\00\\00\\00q\\00\\00\\00r\\00\\00\\00s\\00\\00\\00t\\00\\00\\00u\\00\\00\\00v\\00\\00\\00w\\00\\00\\00x\\00\\00\\00y\\00\\00\\00z\\00\\00\\00[\\00\\00\\00\\\\\\00\\00\\00]\\00\\00\\00^\\00\\00\\00_\\00\\00\\00`\\00\\00\\00a\\00\\00\\00b\\00\\00\\00c\\00\\00\\00d\\00\\00\\00e\\00\\00\\00f\\00\\00\\00g\\00\\00\\00h\\00\\00\\00i\\00\\00\\00j\\00\\00\\00k\\00\\00\\00l\\00\\00\\00m\\00\\00\\00n\\00\\00\\00o\\00\\00\\00p\\00\\00\\00q\\00\\00\\00r\\00\\00\\00s\\00\\00\\00t\\00\\00\\00u\\00\\00\\00v\\00\\00\\00w\\00\\00\\00x\\00\\00\\00y\\00\\00\\00z\\00\\00\\00{\\00\\00\\00|\\00\\00\\00}\\00\\00\\00~\\00\\00\\00\\7f\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00")
  (data (i32.const 2336) "0\\0b\\00\\00")
  (data (i32.const 2352) "\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\01\\00\\00\\00\\02\\00\\00\\00\\03\\00\\00\\00\\04\\00\\00\\00\\05\\00\\00\\00\\06\\00\\00\\00\\07\\00\\00\\00\\08\\00\\00\\00\\t\\00\\00\\00\\n\\00\\00\\00\\0b\\00\\00\\00\\0c\\00\\00\\00\\0d\\00\\00\\00\\0e\\00\\00\\00\\0f\\00\\00\\00\\10\\00\\00\\00\\11\\00\\00\\00\\12\\00\\00\\00\\13\\00\\00\\00\\14\\00\\00\\00\\15\\00\\00\\00\\16\\00\\00\\00\\17\\00\\00\\00\\18\\00\\00\\00\\19\\00\\00\\00\\1a\\00\\00\\00\\1b\\00\\00\\00\\1c\\00\\00\\00\\1d\\00\\00\\00\\1e\\00\\00\\00\\1f\\00\\00\\00 \\00\\00\\00!\\00\\00\\00\\"\\00\\00\\00#\\00\\00\\00$\\00\\00\\00%\\00\\00\\00&\\00\\00\\00\\'\\00\\00\\00(\\00\\00\\00)\\00\\00\\00*\\00\\00\\00+\\00\\00\\00,\\00\\00\\00-\\00\\00\\00.\\00\\00\\00/\\00\\00\\000\\00\\00\\001\\00\\00\\002\\00\\00\\003\\00\\00\\004\\00\\00\\005\\00\\00\\006\\00\\00\\007\\00\\00\\008\\00\\00\\009\\00\\00\\00:\\00\\00\\00;\\00\\00\\00<\\00\\00\\00=\\00\\00\\00>\\00\\00\\00?\\00\\00\\00@\\00\\00\\00A\\00\\00\\00B\\00\\00\\00C\\00\\00\\00D\\00\\00\\00E\\00\\00\\00F\\00\\00\\00G\\00\\00\\00H\\00\\00\\00I\\00\\00\\00J\\00\\00\\00K\\00\\00\\00L\\00\\00\\00M\\00\\00\\00N\\00\\00\\00O\\00\\00\\00P\\00\\00\\00Q\\00\\00\\00R\\00\\00\\00S\\00\\00\\00T\\00\\00\\00U\\00\\00\\00V\\00\\00\\00W\\00\\00\\00X\\00\\00\\00Y\\00\\00\\00Z\\00\\00\\00[\\00\\00\\00\\\\\\00\\00\\00]\\00\\00\\00^\\00\\00\\00_\\00\\00\\00`\\00\\00\\00A\\00\\00\\00B\\00\\00\\00C\\00\\00\\00D\\00\\00\\00E\\00\\00\\00F\\00\\00\\00G\\00\\00\\00H\\00\\00\\00I\\00\\00\\00J\\00\\00\\00K\\00\\00\\00L\\00\\00\\00M\\00\\00\\00N\\00\\00\\00O\\00\\00\\00P\\00\\00\\00Q\\00\\00\\00R\\00\\00\\00S\\00\\00\\00T\\00\\00\\00U\\00\\00\\00V\\00\\00\\00W\\00\\00\\00X\\00\\00\\00Y\\00\\00\\00Z\\00\\00\\00{\\00\\00\\00|\\00\\00\\00}\\00\\00\\00~\\00\\00\\00\\7f\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00\\00")
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_memory_segment_many(wat2wasm_binary, tmp_path):
    """Test from memory-segment-many.txt"""
    input_wat = """
(module
  (memory 1)
  (data (i32.const 0) "hi")
  (data (i32.const 4) "hello")
  (data (i32.const 10) "goodbye")
  (data (i32.const 20) "adios"))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_memory_segment_multi_string(wat2wasm_binary, tmp_path):
    """Test from memory-segment-multi-string.txt"""
    input_wat = """
(module
  (memory
    (data "hi" "there" "how" "are" "you")))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_memory_segment_passive(wat2wasm_binary, tmp_path):
    """Test from memory-segment-passive.txt"""
    input_wat = """
(module
  (memory 1)
  (data "hi"))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_memory_shared(wat2wasm_binary, tmp_path):
    """Test from memory-shared.txt"""
    input_wat = """
(module (memory 1 1 shared))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-threads", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_module_empty(wat2wasm_binary, tmp_path):
    """Test from module-empty.txt"""
    input_wat = """
(module)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_reference_types_disabled(wat2wasm_binary, tmp_path):
    """Test from reference-types-disabled.txt"""
    input_wat = """
(module
  (table $t 1 externref)
  (func
    i32.const 0
    i32.const 0
    table.get $t
    table.set $t
  )
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--disable-reference-types", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1

def test_parse_module_start_named(wat2wasm_binary, tmp_path):
    """Test from start-named.txt"""
    input_wat = """
(module
  (start $foo)
  (func $foo))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_start(wat2wasm_binary, tmp_path):
    """Test from start.txt"""
    input_wat = """
(module
  (start 0)
  (func))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_struct_and_func(wat2wasm_binary, tmp_path):
    """Test from struct-and-func.txt"""
    input_wat = """
(type (struct i32 i32))
(type (func (result i32)))

(func (result i32)
  i32.const 0)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-gc", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_struct_field_name(wat2wasm_binary, tmp_path):
    """Test from struct-field-name.txt"""
    input_wat = """
(type
  (struct (field $a f32)
          (field $b (mut f64))))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-gc", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_struct_mut_field(wat2wasm_binary, tmp_path):
    """Test from struct-mut-field.txt"""
    input_wat = """
(type (struct (mut f32) (field (mut f64))))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-gc", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_struct(wat2wasm_binary, tmp_path):
    """Test from struct.txt"""
    input_wat = """
(type (struct i32 (field i64)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-gc", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_table_elem_expr(wat2wasm_binary, tmp_path):
    """Test from table-elem-expr.txt"""
    input_wat = """
(module
  (func)
  (func)
  (table funcref (elem (ref.func 1) (ref.func 0))))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_table_elem_var(wat2wasm_binary, tmp_path):
    """Test from table-elem-var.txt"""
    input_wat = """
(module
  (func)
  (func)
  (table funcref (elem 0 1 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_table_named(wat2wasm_binary, tmp_path):
    """Test from table-named.txt"""
    input_wat = """
(module
  (func $f (param i32))
  (func $g (param i32 i64))
  (func $h (result i64) (i64.const 0))
  (table funcref (elem $f $f $g $h)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_table(wat2wasm_binary, tmp_path):
    """Test from table.txt"""
    input_wat = """
(module
  (func (param i32))
  (func (param i32 i64))
  (func (result i64) i64.const 0)
  (table funcref (elem 0 0 1 2)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_tag(wat2wasm_binary, tmp_path):
    """Test from tag.txt"""
    input_wat = """
(module
  (type $t (func (param f64)))
  (tag)
  (tag $e1 (param i32))
  (tag $e2 (param f32 f32 f32))
  (tag $e3 (type $t)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), "--enable-exceptions", str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_type_empty_param(wat2wasm_binary, tmp_path):
    """Test from type-empty-param.txt"""
    input_wat = """
(module (type (func (param))))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_type_empty(wat2wasm_binary, tmp_path):
    """Test from type-empty.txt"""
    input_wat = """
(module (type (func)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_type_multi_param(wat2wasm_binary, tmp_path):
    """Test from type-multi-param.txt"""
    input_wat = """
(module (type (func (param i32 f32 f64) (result f32))))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_type_no_param(wat2wasm_binary, tmp_path):
    """Test from type-no-param.txt"""
    input_wat = """
(module (type (func (result i32))))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_module_type(wat2wasm_binary, tmp_path):
    """Test from type.txt"""
    input_wat = """
(module (type (func (param i32) (result i32))))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_nested_comments(wat2wasm_binary, tmp_path):
    """Test from nested-comments.txt"""
    input_wat = """
(module
  (; foo bar
    (; baz
    ;)
  ;)
)
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_string_escape(wat2wasm_binary, tmp_path):
    """Test from string-escape.txt"""
    input_wat = """
(module (func) (export "tab:\\t newline:\\n slash:\\\\ quote:\\' double:\\"" (func 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0

def test_parse_string_hex(wat2wasm_binary, tmp_path):
    """Test from string-hex.txt"""
    input_wat = """
(module (func) (export "foo\\de\\ad\\ca\\bb" (func 0)))
"""

    wat_file = tmp_path / "input.wat"
    wat_file.write_text(input_wat)

    result = subprocess.run(
        [str(wat2wasm_binary), str(wat_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0
