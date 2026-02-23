"""
Integration tests for jq/gojq JSON processor.

Total: 430 tests (17 basic + 413 from jq.test)
Tests use -c (compact) flag and parse outputs as JSON for semantic comparison.
"""

import subprocess
import pytest
import json
from pathlib import Path

class TestArray:
    """Array tests - 177 cases."""

    def test_array_7(self, jq_binary):
        """Test: []"""
        program = '[]'
        input_json = 'null'
        expected_outputs = ['[]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_18(self, jq_binary):
        """Test: [.[]|tojson|fromjson]"""
        program = '[.[]|tojson|fromjson]'
        input_json = '["foo", 1, ["a", 1, "b", 2, {"foo":"bar"}]]'
        expected_outputs = ['["foo",1,["a",1,"b",2,{"foo":"bar"}]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_29(self, jq_binary):
        """Test: [.[]|.foo?]"""
        program = '[.[]|.foo?]'
        input_json = '[1,[2],{"foo":3,"bar":4},{},{"foo":5}]'
        expected_outputs = ['[3,null,5]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_30(self, jq_binary):
        """Test: [.[]|.foo?.bar?]"""
        program = '[.[]|.foo?.bar?]'
        input_json = '[1,[2],[],{"foo":3},{"foo":{"bar":4}},{}]'
        expected_outputs = ['[4,null]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_31(self, jq_binary):
        """Test: [..]"""
        program = '[..]'
        input_json = '[1,[[2]],{ "a":[1]}]'
        expected_outputs = ['[[1,[[2]],{"a":[1]}],1,[[2]],[2],2,{"a":[1]},[1],1]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_32(self, jq_binary):
        """Test: [.[]|.[]?]"""
        program = '[.[]|.[]?]'
        input_json = '[1,null,[],[1,[2,[[3]]]],[{}],[{"a":[1,[2]]}]]'
        expected_outputs = ['[1,[2,[[3]]],{},{"a":[1,[2]]}]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_33(self, jq_binary):
        """Test: [.[]|.[1:3]?]"""
        program = '[.[]|.[1:3]?]'
        input_json = '[1,null,true,false,"abcdef",{},{"a":1,"b":2},[],[1,2,3,4,5],[1,2]]'
        expected_outputs = ['[null,"bc",[],[2,3],[2]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_34(self, jq_binary):
        """Test: map(try .a[] catch ., try .a.[] catch ., .a[]?, .a.[]?)"""
        program = 'map(try .a[] catch ., try .a.[] catch ., .a[]?, .a.[]?)'
        input_json = '[{"a": [1,2]}, {"a": 123}]'
        expected_outputs = ['[1,2,1,2,1,2,1,2,"Cannot iterate over number (123)","Cannot iterate over number (123)"]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_39(self, jq_binary):
        """Test: .[]"""
        program = '.[]'
        input_json = '[1,2,3]'
        expected_outputs = ['1', '2', '3']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_42(self, jq_binary):
        """Test: [.]"""
        program = '[.]'
        input_json = '[2]'
        expected_outputs = ['[[2]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_43(self, jq_binary):
        """Test: [[2]]"""
        program = '[[2]]'
        input_json = '[3]'
        expected_outputs = ['[[2]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_44(self, jq_binary):
        """Test: [{}]"""
        program = '[{}]'
        input_json = '[2]'
        expected_outputs = ['[{}]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_45(self, jq_binary):
        """Test: [.[]]"""
        program = '[.[]]'
        input_json = '["a"]'
        expected_outputs = ['["a"]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_46(self, jq_binary):
        """Test: [(.,1),((.,.[]),(2,3))]"""
        program = '[(.,1),((.,.[]),(2,3))]'
        input_json = '["a","b"]'
        expected_outputs = ['[["a","b"],1,["a","b"],"a","b",2,3]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_47(self, jq_binary):
        """Test: [([5,5][]),.,.[]]"""
        program = '[([5,5][]),.,.[]]'
        input_json = '[1,2,3]'
        expected_outputs = ['[5,5,[1,2,3],1,2,3]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_49(self, jq_binary):
        """Test: [.[-4,-3,-2,-1,0,1,2,3]]"""
        program = '[.[-4,-3,-2,-1,0,1,2,3]]'
        input_json = '[1,2,3]'
        expected_outputs = ['[null,1,2,3,1,2,3,null]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_50(self, jq_binary):
        """Test: [range(0;10)]"""
        program = '[range(0;10)]'
        input_json = 'null'
        expected_outputs = ['[0,1,2,3,4,5,6,7,8,9]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_51(self, jq_binary):
        """Test: [range(0,1;3,4)]"""
        program = '[range(0,1;3,4)]'
        input_json = 'null'
        expected_outputs = ['[0,1,2, 0,1,2,3, 1,2, 1,2,3]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_52(self, jq_binary):
        """Test: [range(0;10;3)]"""
        program = '[range(0;10;3)]'
        input_json = 'null'
        expected_outputs = ['[0,3,6,9]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_53(self, jq_binary):
        """Test: [range(0;10;-1)]"""
        program = '[range(0;10;-1)]'
        input_json = 'null'
        expected_outputs = ['[]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_54(self, jq_binary):
        """Test: [range(0;-5;-1)]"""
        program = '[range(0;-5;-1)]'
        input_json = 'null'
        expected_outputs = ['[0,-1,-2,-3,-4]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_55(self, jq_binary):
        """Test: [range(0,1;4,5;1,2)]"""
        program = '[range(0,1;4,5;1,2)]'
        input_json = 'null'
        expected_outputs = ['[0,1,2,3,0,2, 0,1,2,3,4,0,2,4, 1,2,3,1,3, 1,2,3,4,1,3]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_56(self, jq_binary):
        """Test: [while(.<100; .*2)]"""
        program = '[while(.<100; .*2)]'
        input_json = '1'
        expected_outputs = ['[1,2,4,8,16,32,64]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_57(self, jq_binary):
        """Test: [(label $here | .[] | if .>1 then break $here else . end), \"hi!\"]"""
        program = '[(label $here | .[] | if .>1 then break $here else . end), "hi!"]'
        input_json = '[0,1,2]'
        expected_outputs = ['[0,1,"hi!"]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_58(self, jq_binary):
        """Test: [(label $here | .[] | if .>1 then break $here else . end), \"hi!\"]"""
        program = '[(label $here | .[] | if .>1 then break $here else . end), "hi!"]'
        input_json = '[0,2,1]'
        expected_outputs = ['[0,"hi!"]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_59(self, jq_binary):
        """Test: [.[]|[.,1]|until(.[0] < 1; [.[0] - 1, .[1] * .[0]])|.[1]]"""
        program = '[.[]|[.,1]|until(.[0] < 1; [.[0] - 1, .[1] * .[0]])|.[1]]'
        input_json = '[1,2,3,4,5]'
        expected_outputs = ['[1,2,6,24,120]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_60(self, jq_binary):
        """Test: [label $out | foreach .[] as $item ([3, null]; if .[0] < 1 then break $out else ..."""
        program = '[label $out | foreach .[] as $item ([3, null]; if .[0] < 1 then break $out else [.[0] -1, $item] end; .[1])]'
        input_json = '[11,22,33,44,55,66,77,88,99]'
        expected_outputs = ['[11,22,33]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_61(self, jq_binary):
        """Test: [foreach range(5) as $item (0; $item)]"""
        program = '[foreach range(5) as $item (0; $item)]'
        input_json = 'null'
        expected_outputs = ['[0,1,2,3,4]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_62(self, jq_binary):
        """Test: [foreach .[] as [$i, $j] (0; . + $i - $j)]"""
        program = '[foreach .[] as [$i, $j] (0; . + $i - $j)]'
        input_json = '[[2,1], [5,3], [6,4]]'
        expected_outputs = ['[1,3,5]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_63(self, jq_binary):
        """Test: [foreach .[] as {a:$a} (0; . + $a; -.)]"""
        program = '[foreach .[] as {a:$a} (0; . + $a; -.)]'
        input_json = '[{"a":1}, {"b":2}, {"a":3, "b":4}]'
        expected_outputs = ['[-1, -1, -4]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_64(self, jq_binary):
        """Test: [limit(3; .[])]"""
        program = '[limit(3; .[])]'
        input_json = '[11,22,33,44,55,66,77,88,99]'
        expected_outputs = ['[11,22,33]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_65(self, jq_binary):
        """Test: [limit(0; error)]"""
        program = '[limit(0; error)]'
        input_json = '"badness"'
        expected_outputs = ['[]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_66(self, jq_binary):
        """Test: [limit(1; 1, error)]"""
        program = '[limit(1; 1, error)]'
        input_json = '"badness"'
        expected_outputs = ['[1]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_67(self, jq_binary):
        """Test: [first(range(.)), last(range(.))]"""
        program = '[first(range(.)), last(range(.))]'
        input_json = '10'
        expected_outputs = ['[0,9]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_68(self, jq_binary):
        """Test: [nth(0,5,9,10,15; range(.)), try nth(-1; range(.)) catch .]"""
        program = '[nth(0,5,9,10,15; range(.)), try nth(-1; range(.)) catch .]'
        input_json = '10'
        expected_outputs = ['[0,5,9,"nth doesn\'t support negative indices"]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_70(self, jq_binary):
        """Test: [limit(5,7; range(9))]"""
        program = '[limit(5,7; range(9))]'
        input_json = 'null'
        expected_outputs = ['[0,1,2,3,4,0,1,2,3,4,5,6]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_71(self, jq_binary):
        """Test: [nth(5,7; range(9;0;-1))]"""
        program = '[nth(5,7; range(9;0;-1))]'
        input_json = 'null'
        expected_outputs = ['[4,2]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_72(self, jq_binary):
        """Test: [range(0,1,2;4,3,2;2,3)]"""
        program = '[range(0,1,2;4,3,2;2,3)]'
        input_json = 'null'
        expected_outputs = ['[0,2,0,3,0,2,0,0,0,1,3,1,1,1,1,1,2,2,2,2]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_73(self, jq_binary):
        """Test: [range(3,5)]"""
        program = '[range(3,5)]'
        input_json = 'null'
        expected_outputs = ['[0,1,2,0,1,2,3,4]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_74(self, jq_binary):
        """Test: [(index(\",\",\"|\"), rindex(\",\",\"|\")), indices(\",\",\"|\")]"""
        program = '[(index(",","|"), rindex(",","|")), indices(",","|")]'
        input_json = '"a,b|c,d,e||f,g,h,|,|,i,j"'
        expected_outputs = ['[1,3,22,19,[1,5,7,12,14,16,18,20,22],[3,9,10,17,19]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_76(self, jq_binary):
        """Test: [.[]|join(\"a\")]"""
        program = '[.[]|join("a")]'
        input_json = '[[],[""],["",""],["","",""]]'
        expected_outputs = ['["","","a","aa"]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_78(self, jq_binary):
        """Test: [.[3:2], .[-5:4], .[:-2], .[-2:], .[3:3][1:], .[10:]]"""
        program = '[.[3:2], .[-5:4], .[:-2], .[-2:], .[3:3][1:], .[10:]]'
        input_json = '[0,1,2,3,4,5,6]'
        expected_outputs = ['[[], [2,3], [0,1,2,3,4], [5,6], [], []]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_79(self, jq_binary):
        """Test: [.[3:2], .[-5:4], .[:-2], .[-2:], .[3:3][1:], .[10:]]"""
        program = '[.[3:2], .[-5:4], .[:-2], .[-2:], .[3:3][1:], .[10:]]'
        input_json = '"abcdefghi"'
        expected_outputs = ['["","","abcdefg","hi","",""]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_84(self, jq_binary):
        """Test: [1,2,3][] as $x | [[4,5,6,7][$x]]"""
        program = '[1,2,3][] as $x | [[4,5,6,7][$x]]'
        input_json = 'null'
        expected_outputs = ['[5]', '[6]', '[7]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_87(self, jq_binary):
        """Test: [1, {c:3, d:4}] as [$a, {c:$b, b:$c}] | $a, $b, $c"""
        program = '[1, {c:3, d:4}] as [$a, {c:$b, b:$c}] | $a, $b, $c'
        input_json = 'null'
        expected_outputs = ['1', '3', 'null']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_89(self, jq_binary):
        """Test: .[] as [$a, $b] | [$b, $a]"""
        program = '.[] as [$a, $b] | [$b, $a]'
        input_json = '[[1], [1, 2, 3]]'
        expected_outputs = ['[null, 1]', '[2, 1]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_101(self, jq_binary):
        """Test: [1,2,3] + [.]"""
        program = '[1,2,3] + [.]'
        input_json = 'null'
        expected_outputs = ['[1,2,3,null]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_106(self, jq_binary):
        """Test: [1,2,3,4,1] - [.,3]"""
        program = '[1,2,3,4,1] - [.,3]'
        input_json = '1'
        expected_outputs = ['[2,4]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_107(self, jq_binary):
        """Test: [10 * 20, 20 / .]"""
        program = '[10 * 20, 20 / .]'
        input_json = '4'
        expected_outputs = ['[200, 5]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_109(self, jq_binary):
        """Test: [16 / 4 / 2, 16 / 4 * 2, 16 - 4 - 2, 16 - 4 + 2]"""
        program = '[16 / 4 / 2, 16 / 4 * 2, 16 - 4 - 2, 16 - 4 + 2]'
        input_json = 'null'
        expected_outputs = ['[2, 8, 10, 14]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_117(self, jq_binary):
        """Test: [(infinite, -infinite) % (1, -1, infinite)]"""
        program = '[(infinite, -infinite) % (1, -1, infinite)]'
        input_json = 'null'
        expected_outputs = ['[0,0,0,0,0,-1]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_118(self, jq_binary):
        """Test: [nan % 1, 1 % nan | isnan]"""
        program = '[nan % 1, 1 % nan | isnan]'
        input_json = 'null'
        expected_outputs = ['[true,true]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_120(self, jq_binary):
        """Test: [{\"a\":42},.object,10,.num,false,true,null,\"b\",[1,4]] | .[] as $x | [$x == .[]]"""
        program = '[{"a":42},.object,10,.num,false,true,null,"b",[1,4]] | .[] as $x | [$x == .[]]'
        input_json = '{"object": {"a":42}, "num":10.0}'
        expected_outputs = ['[true,  true,  false, false, false, false, false, false, false]', '[true,  true,  false, false, false, false, false, false, false]', '[false, false, true,  true,  false, false, false, false, false]', '[false, false, true,  true,  false, false, false, false, false]', '[false, false, false, false, true,  false, false, false, false]', '[false, false, false, false, false, true,  false, false, false]', '[false, false, false, false, false, false, true,  false, false]', '[false, false, false, false, false, false, false, true,  false]', '[false, false, false, false, false, false, false, false, true ]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_121(self, jq_binary):
        """Test: [.[] | length]"""
        program = '[.[] | length]'
        input_json = '[[], {}, [1,2], {"a":42}, "asdf", "\\u03bc"]'
        expected_outputs = ['[0, 0, 2, 1, 4, 1]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_123(self, jq_binary):
        """Test: [.[] | try utf8bytelength catch .]"""
        program = '[.[] | try utf8bytelength catch .]'
        input_json = '[[], {}, [1,2], 55, true, false]'
        expected_outputs = ['["array ([]) only strings have UTF-8 byte length","object ({}) only strings have UTF-8 byte length","array ([1,2]) only strings have UTF-8 byte length","number (55) only strings have UTF-8 byte length","boolean (true) only strings have UTF-8 byte length","boolean (false) only strings have UTF-8 byte length"]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_125(self, jq_binary):
        """Test: [1,2,empty,3,empty,4]"""
        program = '[1,2,empty,3,empty,4]'
        input_json = 'null'
        expected_outputs = ['[1,2,3,4]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_137(self, jq_binary):
        """Test: [1,2,3]"""
        program = '[1,2,3]'
        input_json = '[5,6]'
        expected_outputs = ['[1,2,3]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_138(self, jq_binary):
        """Test: [.[]|floor]"""
        program = '[.[]|floor]'
        input_json = '[-1.1,1.1,1.9]'
        expected_outputs = ['[-2, 1, 1]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_139(self, jq_binary):
        """Test: [.[]|sqrt]"""
        program = '[.[]|sqrt]'
        input_json = '[4,9]'
        expected_outputs = ['[2,3]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_142(self, jq_binary):
        """Test: [(3.141592 / 2) * (range(0;20) / 20)|cos * 1000000|floor / 1000000]"""
        program = '[(3.141592 / 2) * (range(0;20) / 20)|cos * 1000000|floor / 1000000]'
        input_json = 'null'
        expected_outputs = ['[1,0.996917,0.987688,0.972369,0.951056,0.923879,0.891006,0.85264,0.809017,0.760406,0.707106,0.649448,0.587785,0.522498,0.45399,0.382683,0.309017,0.233445,0.156434,0.078459]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_143(self, jq_binary):
        """Test: [(3.141592 / 2) * (range(0;20) / 20)|sin * 1000000|floor / 1000000]"""
        program = '[(3.141592 / 2) * (range(0;20) / 20)|sin * 1000000|floor / 1000000]'
        input_json = 'null'
        expected_outputs = ['[0,0.078459,0.156434,0.233445,0.309016,0.382683,0.45399,0.522498,0.587785,0.649447,0.707106,0.760405,0.809016,0.85264,0.891006,0.923879,0.951056,0.972369,0.987688,0.996917]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_147(self, jq_binary):
        """Test: def x(a;b): a as $a | b as $b | $a + $b; def y($a;$b): $a + $b; def check(a;b): ..."""
        program = 'def x(a;b): a as $a | b as $b | $a + $b; def y($a;$b): $a + $b; def check(a;b): [x(a;b)] == [y(a;b)]; check(.[];.[]*2)'
        input_json = '[1,2,3]'
        expected_outputs = ['true']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_148(self, jq_binary):
        """Test: [[20,10][1,0] as $x | def f: (100,200) as $y | def g: [$x + $y, .]; . + $x | g; ..."""
        program = '[[20,10][1,0] as $x | def f: (100,200) as $y | def g: [$x + $y, .]; . + $x | g; f[0] | [f][0][1] | f]'
        input_json = '999999999'
        expected_outputs = ['[[110.0, 130.0], [210.0, 130.0], [110.0, 230.0], [210.0, 230.0], [120.0, 160.0], [220.0, 160.0], [120.0, 260.0], [220.0, 260.0]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_149(self, jq_binary):
        """Test: def fac: if . == 1 then 1 else . * (. - 1 | fac) end; [.[] | fac]"""
        program = 'def fac: if . == 1 then 1 else . * (. - 1 | fac) end; [.[] | fac]'
        input_json = '[1,2,3,4]'
        expected_outputs = ['[1,2,6,24]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_150(self, jq_binary):
        """Test: reduce .[] as $x (0; . + $x)"""
        program = 'reduce .[] as $x (0; . + $x)'
        input_json = '[1,2,4]'
        expected_outputs = ['7']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_151(self, jq_binary):
        """Test: reduce .[] as [$i, {j:$j}] (0; . + $i - $j)"""
        program = 'reduce .[] as [$i, {j:$j}] (0; . + $i - $j)'
        input_json = '[[2,{"j":1}], [5,{"j":3}], [6,{"j":4}]]'
        expected_outputs = ['5']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_156(self, jq_binary):
        """Test: .[] | . as {$a, b: [$c, {$d}]} ?// [$a, {$b}, $e] ?// $f | [$a, $b, $c, $d, $e, ..."""
        program = '.[] | . as {$a, b: [$c, {$d}]} ?// [$a, {$b}, $e] ?// $f | [$a, $b, $c, $d, $e, $f]'
        input_json = '[{"a":1, "b":[2,{"d":3}]}, [4, {"b":5, "c":6}, 7, 8, 9], "foo"]'
        expected_outputs = ['[1, null, 2, 3, null, null]', '[4, 5, null, null, 7, null]', '[null, null, null, null, null, "foo"]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_157(self, jq_binary):
        """Test: .[] | . as {a:$a} ?// {a:$a} ?// $a | $a"""
        program = '.[] | . as {a:$a} ?// {a:$a} ?// $a | $a'
        input_json = '[[3],[4],[5],6]'
        expected_outputs = ['[3]', '[4]', '[5]', '6']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_158(self, jq_binary):
        """Test: .[] as {a:$a} ?// {a:$a} ?// $a | $a"""
        program = '.[] as {a:$a} ?// {a:$a} ?// $a | $a'
        input_json = '[[3],[4],[5],6]'
        expected_outputs = ['[3]', '[4]', '[5]', '6']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_159(self, jq_binary):
        """Test: [[3],[4],[5],6][] | . as {a:$a} ?// {a:$a} ?// $a | $a"""
        program = '[[3],[4],[5],6][] | . as {a:$a} ?// {a:$a} ?// $a | $a'
        input_json = 'null'
        expected_outputs = ['[3]', '[4]', '[5]', '6']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_160(self, jq_binary):
        """Test: [[3],[4],[5],6] | .[] as {a:$a} ?// {a:$a} ?// $a | $a"""
        program = '[[3],[4],[5],6] | .[] as {a:$a} ?// {a:$a} ?// $a | $a'
        input_json = 'null'
        expected_outputs = ['[3]', '[4]', '[5]', '6']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_161(self, jq_binary):
        """Test: .[] | . as {a:$a} ?// $a ?// {a:$a} | $a"""
        program = '.[] | . as {a:$a} ?// $a ?// {a:$a} | $a'
        input_json = '[[3],[4],[5],6]'
        expected_outputs = ['[3]', '[4]', '[5]', '6']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_162(self, jq_binary):
        """Test: .[] as {a:$a} ?// $a ?// {a:$a} | $a"""
        program = '.[] as {a:$a} ?// $a ?// {a:$a} | $a'
        input_json = '[[3],[4],[5],6]'
        expected_outputs = ['[3]', '[4]', '[5]', '6']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_163(self, jq_binary):
        """Test: [[3],[4],[5],6][] | . as {a:$a} ?// $a ?// {a:$a} | $a"""
        program = '[[3],[4],[5],6][] | . as {a:$a} ?// $a ?// {a:$a} | $a'
        input_json = 'null'
        expected_outputs = ['[3]', '[4]', '[5]', '6']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_164(self, jq_binary):
        """Test: [[3],[4],[5],6] | .[] as {a:$a} ?// $a ?// {a:$a} | $a"""
        program = '[[3],[4],[5],6] | .[] as {a:$a} ?// $a ?// {a:$a} | $a'
        input_json = 'null'
        expected_outputs = ['[3]', '[4]', '[5]', '6']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_165(self, jq_binary):
        """Test: .[] | . as $a ?// {a:$a} ?// {a:$a} | $a"""
        program = '.[] | . as $a ?// {a:$a} ?// {a:$a} | $a'
        input_json = '[[3],[4],[5],6]'
        expected_outputs = ['[3]', '[4]', '[5]', '6']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_166(self, jq_binary):
        """Test: .[] as $a ?// {a:$a} ?// {a:$a} | $a"""
        program = '.[] as $a ?// {a:$a} ?// {a:$a} | $a'
        input_json = '[[3],[4],[5],6]'
        expected_outputs = ['[3]', '[4]', '[5]', '6']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_167(self, jq_binary):
        """Test: [[3],[4],[5],6][] | . as $a ?// {a:$a} ?// {a:$a} | $a"""
        program = '[[3],[4],[5],6][] | . as $a ?// {a:$a} ?// {a:$a} | $a'
        input_json = 'null'
        expected_outputs = ['[3]', '[4]', '[5]', '6']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_168(self, jq_binary):
        """Test: [[3],[4],[5],6] | .[] as $a ?// {a:$a} ?// {a:$a} | $a"""
        program = '[[3],[4],[5],6] | .[] as $a ?// {a:$a} ?// {a:$a} | $a'
        input_json = 'null'
        expected_outputs = ['[3]', '[4]', '[5]', '6']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_179(self, jq_binary):
        """Test: [any,all]"""
        program = '[any,all]'
        input_json = '[]'
        expected_outputs = ['[false,true]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_180(self, jq_binary):
        """Test: [any,all]"""
        program = '[any,all]'
        input_json = '[true]'
        expected_outputs = ['[true,true]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_181(self, jq_binary):
        """Test: [any,all]"""
        program = '[any,all]'
        input_json = '[false]'
        expected_outputs = ['[false,false]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_182(self, jq_binary):
        """Test: [any,all]"""
        program = '[any,all]'
        input_json = '[true,false]'
        expected_outputs = ['[true,false]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_183(self, jq_binary):
        """Test: [any,all]"""
        program = '[any,all]'
        input_json = '[null,null,true]'
        expected_outputs = ['[true,false]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_185(self, jq_binary):
        """Test: path(.[] | select(.>3))"""
        program = 'path(.[] | select(.>3))'
        input_json = '[1,5,3]'
        expected_outputs = ['[1]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_190(self, jq_binary):
        """Test: try path(.a | map(select(.b == 0)) | .[]) catch ."""
        program = 'try path(.a | map(select(.b == 0)) | .[]) catch .'
        input_json = '{"a":[{"b":0}]}'
        expected_outputs = ['"Invalid path expression near attempt to iterate through [{\\"b\\":0}]"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_192(self, jq_binary):
        """Test: [paths]"""
        program = '[paths]'
        input_json = '[1,[[],{"a":2}]]'
        expected_outputs = ['[[0],[1],[1,0],[1,1],[1,1,"a"]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_193(self, jq_binary):
        """Test: [\"foo\",1] as $p | getpath($p), setpath($p; 20), delpaths([$p])"""
        program = '["foo",1] as $p | getpath($p), setpath($p; 20), delpaths([$p])'
        input_json = '{"bar": 42, "foo": ["a", "b", "c", "d"]}'
        expected_outputs = ['"b"', '{"bar": 42, "foo": ["a", 20, "c", "d"]}', '{"bar": 42, "foo": ["a", "c", "d"]}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_196(self, jq_binary):
        """Test: [\"foo\",1] as $p | getpath($p), setpath($p; 20), delpaths([$p])"""
        program = '["foo",1] as $p | getpath($p), setpath($p; 20), delpaths([$p])'
        input_json = '{"bar":false}'
        expected_outputs = ['null', '{"bar":false, "foo": [null, 20]}', '{"bar":false}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_209(self, jq_binary):
        """Test: .[] += 2, .[] *= 2, .[] -= 2, .[] /= 2, .[] %=2"""
        program = '.[] += 2, .[] *= 2, .[] -= 2, .[] /= 2, .[] %=2'
        input_json = '[1,3,5]'
        expected_outputs = ['[3,5,7]', '[2,6,10]', '[-1,1,3]', '[0.5, 1.5, 2.5]', '[1,1,1]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_210(self, jq_binary):
        """Test: [.[] % 7]"""
        program = '[.[] % 7]'
        input_json = '[-7,-6,-5,-4,-3,-2,-1,0,1,2,3,4,5,6,7]'
        expected_outputs = ['[0,-6,-5,-4,-3,-2,-1,0,1,2,3,4,5,6,0]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_213(self, jq_binary):
        """Test: def inc(x): x |= .+1; inc(.[].a)"""
        program = 'def inc(x): x |= .+1; inc(.[].a)'
        input_json = '[{"a":1,"b":2},{"a":2,"b":4},{"a":7,"b":8}]'
        expected_outputs = ['[{"a":2,"b":2},{"a":3,"b":4},{"a":8,"b":8}]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_214(self, jq_binary):
        """Test: .[] | try (getpath([\"a\",0,\"b\"]) |= 5) catch ."""
        program = '.[] | try (getpath(["a",0,"b"]) |= 5) catch .'
        input_json = '[null,{"b":0},{"a":0},{"a":null},{"a":[0,1]},{"a":{"b":1}},{"a":[{}]},{"a":[{"c":3}]}]'
        expected_outputs = ['{"a":[{"b":5}]}', '{"b":0,"a":[{"b":5}]}', '"Cannot index number with number"', '{"a":[{"b":5}]}', '"Cannot index number with string \\"b\\""', '"Cannot index object with number"', '{"a":[{"b":5}]}', '{"a":[{"c":3,"b":5}]}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_215(self, jq_binary):
        """Test: (.[] | select(. >= 2)) |= empty"""
        program = '(.[] | select(. >= 2)) |= empty'
        input_json = '[1,5,3,0,7]'
        expected_outputs = ['[1,0]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_216(self, jq_binary):
        """Test: .[] |= select(. % 2 == 0)"""
        program = '.[] |= select(. % 2 == 0)'
        input_json = '[0,1,2,3,4,5]'
        expected_outputs = ['[0,2,4]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_224(self, jq_binary):
        """Test: .[] = 1"""
        program = '.[] = 1'
        input_json = '[1,null,Infinity,-Infinity,NaN,-NaN]'
        expected_outputs = ['[1,1,1,1,1,1]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_225(self, jq_binary):
        """Test: [.[] | if .foo then \"yep\" else \"nope\" end]"""
        program = '[.[] | if .foo then "yep" else "nope" end]'
        input_json = '[{"foo":0},{"foo":1},{"foo":[]},{"foo":true},{"foo":false},{"foo":null},{"foo":"foo"},{}]'
        expected_outputs = ['["yep","yep","yep","yep","nope","nope","yep","nope"]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_226(self, jq_binary):
        """Test: [.[] | if .baz then \"strange\" elif .foo then \"yep\" else \"nope\" end]"""
        program = '[.[] | if .baz then "strange" elif .foo then "yep" else "nope" end]'
        input_json = '[{"foo":0},{"foo":1},{"foo":[]},{"foo":true},{"foo":false},{"foo":null},{"foo":"foo"},{}]'
        expected_outputs = ['["yep","yep","yep","yep","nope","nope","yep","nope"]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_227(self, jq_binary):
        """Test: [if 1,null,2 then 3 else 4 end]"""
        program = '[if 1,null,2 then 3 else 4 end]'
        input_json = 'null'
        expected_outputs = ['[3,4,3]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_228(self, jq_binary):
        """Test: [if empty then 3 else 4 end]"""
        program = '[if empty then 3 else 4 end]'
        input_json = 'null'
        expected_outputs = ['[]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_229(self, jq_binary):
        """Test: [if 1 then 3,4 else 5 end]"""
        program = '[if 1 then 3,4 else 5 end]'
        input_json = 'null'
        expected_outputs = ['[3,4]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_230(self, jq_binary):
        """Test: [if null then 3 else 5,6 end]"""
        program = '[if null then 3 else 5,6 end]'
        input_json = 'null'
        expected_outputs = ['[5,6]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_231(self, jq_binary):
        """Test: [if true then 3 end]"""
        program = '[if true then 3 end]'
        input_json = '7'
        expected_outputs = ['[3]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_232(self, jq_binary):
        """Test: [if false then 3 end]"""
        program = '[if false then 3 end]'
        input_json = '7'
        expected_outputs = ['[7]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_233(self, jq_binary):
        """Test: [if false then 3 else . end]"""
        program = '[if false then 3 else . end]'
        input_json = '7'
        expected_outputs = ['[7]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_234(self, jq_binary):
        """Test: [if false then 3 elif false then 4 end]"""
        program = '[if false then 3 elif false then 4 end]'
        input_json = '7'
        expected_outputs = ['[7]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_235(self, jq_binary):
        """Test: [if false then 3 elif false then 4 else . end]"""
        program = '[if false then 3 elif false then 4 else . end]'
        input_json = '7'
        expected_outputs = ['[7]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_236(self, jq_binary):
        """Test: [.[] | [.foo[] // .bar]]"""
        program = '[.[] | [.foo[] // .bar]]'
        input_json = '[{"foo":[1,2], "bar": 42}, {"foo":[1], "bar": null}, {"foo":[null,false,3], "bar": 18}, {"foo":[], "bar":42}, {"foo": [null,false,null], "bar": 41}]'
        expected_outputs = ['[[1,2], [1], [3], [42], [41]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_237(self, jq_binary):
        """Test: .[] //= .[0]"""
        program = '.[] //= .[0]'
        input_json = '["hello",true,false,[false],null]'
        expected_outputs = ['["hello",true,"hello",[false],"hello"]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_238(self, jq_binary):
        """Test: .[] | [.[0] and .[1], .[0] or .[1]]"""
        program = '.[] | [.[0] and .[1], .[0] or .[1]]'
        input_json = '[[true,[]], [false,1], [42,null], [null,false]]'
        expected_outputs = ['[true,true]', '[false,true]', '[false,true]', '[false,false]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_239(self, jq_binary):
        """Test: [.[] | not]"""
        program = '[.[] | not]'
        input_json = '[1,0,false,null,true,"hello"]'
        expected_outputs = ['[false,false,true,true,false,false]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_240(self, jq_binary):
        """Test: [10 > 0, 10 > 10, 10 > 20, 10 < 0, 10 < 10, 10 < 20]"""
        program = '[10 > 0, 10 > 10, 10 > 20, 10 < 0, 10 < 10, 10 < 20]'
        input_json = '{}'
        expected_outputs = ['[true,false,false,false,false,true]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_241(self, jq_binary):
        """Test: [10 >= 0, 10 >= 10, 10 >= 20, 10 <= 0, 10 <= 10, 10 <= 20]"""
        program = '[10 >= 0, 10 >= 10, 10 >= 20, 10 <= 0, 10 <= 10, 10 <= 20]'
        input_json = '{}'
        expected_outputs = ['[true,true,false,false,true,true]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_242(self, jq_binary):
        """Test: [ 10 == 10, 10 != 10, 10 != 11, 10 == 11]"""
        program = '[ 10 == 10, 10 != 10, 10 != 11, 10 == 11]'
        input_json = '{}'
        expected_outputs = ['[true,false,true,false]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_243(self, jq_binary):
        """Test: [\"hello\" == \"hello\", \"hello\" != \"hello\", \"hello\" == \"world\", \"hello\" != \"world\" ..."""
        program = '["hello" == "hello", "hello" != "hello", "hello" == "world", "hello" != "world" ]'
        input_json = '{}'
        expected_outputs = ['[true,false,false,true]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_244(self, jq_binary):
        """Test: [[1,2,3] == [1,2,3], [1,2,3] != [1,2,3], [1,2,3] == [4,5,6], [1,2,3] != [4,5,6]]"""
        program = '[[1,2,3] == [1,2,3], [1,2,3] != [1,2,3], [1,2,3] == [4,5,6], [1,2,3] != [4,5,6]]'
        input_json = '{}'
        expected_outputs = ['[true,false,false,true]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_245(self, jq_binary):
        """Test: [{\"foo\":42} == {\"foo\":42},{\"foo\":42} != {\"foo\":42}, {\"foo\":42} != {\"bar\":42}, {\"..."""
        program = '[{"foo":42} == {"foo":42},{"foo":42} != {"foo":42}, {"foo":42} != {"bar":42}, {"foo":42} == {"bar":42}]'
        input_json = '{}'
        expected_outputs = ['[true,false,true,false]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_246(self, jq_binary):
        """Test: [{\"foo\":[1,2,{\"bar\":18},\"world\"]} == {\"foo\":[1,2,{\"bar\":18},\"world\"]},{\"foo\":[1,..."""
        program = '[{"foo":[1,2,{"bar":18},"world"]} == {"foo":[1,2,{"bar":18},"world"]},{"foo":[1,2,{"bar":18},"world"]} == {"foo":[1,2,{"bar":19},"world"]}]'
        input_json = '{}'
        expected_outputs = ['[true,false]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_247(self, jq_binary):
        """Test: [(\"foo\" | contains(\"foo\")), (\"foobar\" | contains(\"foo\")), (\"foo\" | contains(\"foo..."""
        program = '[("foo" | contains("foo")), ("foobar" | contains("foo")), ("foo" | contains("foobar"))]'
        input_json = '{}'
        expected_outputs = ['[true, true, false]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_248(self, jq_binary):
        """Test: [contains(\"\"), contains(\"\\u0000\")]"""
        program = '[contains(""), contains("\\u0000")]'
        input_json = '"\\u0000"'
        expected_outputs = ['[true, true]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_249(self, jq_binary):
        """Test: [contains(\"\"), contains(\"a\"), contains(\"ab\"), contains(\"c\"), contains(\"d\")]"""
        program = '[contains(""), contains("a"), contains("ab"), contains("c"), contains("d")]'
        input_json = '"ab\\u0000cd"'
        expected_outputs = ['[true, true, true, true, true]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_250(self, jq_binary):
        """Test: [contains(\"cd\"), contains(\"b\\u0000\"), contains(\"ab\\u0000\")]"""
        program = '[contains("cd"), contains("b\\u0000"), contains("ab\\u0000")]'
        input_json = '"ab\\u0000cd"'
        expected_outputs = ['[true, true, true]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_251(self, jq_binary):
        """Test: [contains(\"b\\u0000c\"), contains(\"b\\u0000cd\"), contains(\"b\\u0000cd\")]"""
        program = '[contains("b\\u0000c"), contains("b\\u0000cd"), contains("b\\u0000cd")]'
        input_json = '"ab\\u0000cd"'
        expected_outputs = ['[true, true, true]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_252(self, jq_binary):
        """Test: [contains(\"@\"), contains(\"\\u0000@\"), contains(\"\\u0000what\")]"""
        program = '[contains("@"), contains("\\u0000@"), contains("\\u0000what")]'
        input_json = '"ab\\u0000cd"'
        expected_outputs = ['[false, false, false]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_253(self, jq_binary):
        """Test: [.[]|try if . == 0 then error(\"foo\") elif . == 1 then .a elif . == 2 then empty ..."""
        program = '[.[]|try if . == 0 then error("foo") elif . == 1 then .a elif . == 2 then empty else . end catch .]'
        input_json = '[0,1,2,3]'
        expected_outputs = ['["foo","Cannot index number with string \\"a\\"",3]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_254(self, jq_binary):
        """Test: [.[]|(.a, .a)?]"""
        program = '[.[]|(.a, .a)?]'
        input_json = '[null,true,{"a":1}]'
        expected_outputs = ['[null,null,1,1]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_255(self, jq_binary):
        """Test: [[.[]|[.a,.a]]?]"""
        program = '[[.[]|[.a,.a]]?]'
        input_json = '[null,true,{"a":1}]'
        expected_outputs = ['[]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_256(self, jq_binary):
        """Test: .[] | try error catch ."""
        program = '.[] | try error catch .'
        input_json = '[1,null,2]'
        expected_outputs = ['1', 'null', '2']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_257(self, jq_binary):
        """Test: [.[]|startswith(\"foo\")]"""
        program = '[.[]|startswith("foo")]'
        input_json = '["fo", "foo", "barfoo", "foobar", "barfoob"]'
        expected_outputs = ['[false, true, false, true, false]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_258(self, jq_binary):
        """Test: [.[]|endswith(\"foo\")]"""
        program = '[.[]|endswith("foo")]'
        input_json = '["fo", "foo", "barfoo", "foobar", "barfoob"]'
        expected_outputs = ['[false, true, true, false, false]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_259(self, jq_binary):
        """Test: [.[] | split(\", \")]"""
        program = '[.[] | split(", ")]'
        input_json = '["a,b, c, d, e,f",", a,b, c, d, e,f, "]'
        expected_outputs = ['[["a,b","c","d","e,f"],["","a,b","c","d","e,f",""]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_261(self, jq_binary):
        """Test: [.[]|ltrimstr(\"foo\")]"""
        program = '[.[]|ltrimstr("foo")]'
        input_json = '["fo", "foo", "barfoo", "foobar", "afoo"]'
        expected_outputs = ['["fo","","barfoo","bar","afoo"]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_262(self, jq_binary):
        """Test: [.[]|rtrimstr(\"foo\")]"""
        program = '[.[]|rtrimstr("foo")]'
        input_json = '["fo", "foo", "barfoo", "foobar", "foob"]'
        expected_outputs = ['["fo","","bar","foobar","foob"]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_263(self, jq_binary):
        """Test: [(index(\",\"), rindex(\",\")), indices(\",\")]"""
        program = '[(index(","), rindex(",")), indices(",")]'
        input_json = '"a,bc,def,ghij,klmno"'
        expected_outputs = ['[1,13,[1,4,8,13]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_264(self, jq_binary):
        """Test: [ index(\"aba\"), rindex(\"aba\"), indices(\"aba\") ]"""
        program = '[ index("aba"), rindex("aba"), indices("aba") ]'
        input_json = '"xababababax"'
        expected_outputs = ['[1,7,[1,3,5,7]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_269(self, jq_binary):
        """Test: [.[]|split(\",\")]"""
        program = '[.[]|split(",")]'
        input_json = '["a, bc, def, ghij, jklmn, a,b, c,d, e,f", "a,b,c,d, e,f,g,h"]'
        expected_outputs = ['[["a"," bc"," def"," ghij"," jklmn"," a","b"," c","d"," e","f"],["a","b","c","d"," e","f","g","h"]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_270(self, jq_binary):
        """Test: [.[]|split(\", \")]"""
        program = '[.[]|split(", ")]'
        input_json = '["a, bc, def, ghij, jklmn, a,b, c,d, e,f", "a,b,c,d, e,f,g,h"]'
        expected_outputs = ['[["a","bc","def","ghij","jklmn","a,b","c,d","e,f"],["a,b,c,d","e,f,g,h"]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_271(self, jq_binary):
        """Test: [.[] * 3]"""
        program = '[.[] * 3]'
        input_json = '["a", "ab", "abc"]'
        expected_outputs = ['["aaa", "ababab", "abcabcabc"]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_272(self, jq_binary):
        """Test: [.[] * \"abc\"]"""
        program = '[.[] * "abc"]'
        input_json = '[-1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 3.7, 10.0]'
        expected_outputs = ['[null,null,"","","abc","abc","abcabcabc","abcabcabcabcabcabcabcabcabcabc"]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_273(self, jq_binary):
        """Test: [. * (nan,-nan)]"""
        program = '[. * (nan,-nan)]'
        input_json = '"abc"'
        expected_outputs = ['[null,null]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_274(self, jq_binary):
        """Test: [.[] / \",\"]"""
        program = '[.[] / ","]'
        input_json = '["a, bc, def, ghij, jklmn, a,b, c,d, e,f", "a,b,c,d, e,f,g,h"]'
        expected_outputs = ['[["a"," bc"," def"," ghij"," jklmn"," a","b"," c","d"," e","f"],["a","b","c","d"," e","f","g","h"]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_275(self, jq_binary):
        """Test: [.[] / \", \"]"""
        program = '[.[] / ", "]'
        input_json = '["a, bc, def, ghij, jklmn, a,b, c,d, e,f", "a,b,c,d, e,f,g,h"]'
        expected_outputs = ['[["a","bc","def","ghij","jklmn","a,b","c,d","e,f"],["a,b,c,d","e,f,g,h"]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_278(self, jq_binary):
        """Test: [({foo: 12, bar:13} | contains({foo: 12})), ({foo: 12} | contains({})), ({foo: 1..."""
        program = '[({foo: 12, bar:13} | contains({foo: 12})), ({foo: 12} | contains({})), ({foo: 12, bar:13} | contains({baz:14}))]'
        input_json = '{}'
        expected_outputs = ['[true, true, false]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_285(self, jq_binary):
        """Test: [min, max, min_by(.[1]), max_by(.[1]), min_by(.[2]), max_by(.[2])]"""
        program = '[min, max, min_by(.[1]), max_by(.[1]), min_by(.[2]), max_by(.[2])]'
        input_json = '[[4,2,"a"],[3,1,"a"],[2,4,"a"],[1,3,"a"]]'
        expected_outputs = ['[[1,3,"a"],[4,2,"a"],[3,1,"a"],[2,4,"a"],[4,2,"a"],[1,3,"a"]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_286(self, jq_binary):
        """Test: [min,max,min_by(.),max_by(.)]"""
        program = '[min,max,min_by(.),max_by(.)]'
        input_json = '[]'
        expected_outputs = ['[null,null,null,null]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_288(self, jq_binary):
        """Test: .[] | .error = \"no, it's OK\""""
        program = '.[] | .error = "no, it\'s OK"'
        input_json = '[{"error":true}]'
        expected_outputs = ['{"error": "no, it\'s OK"}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_289(self, jq_binary):
        """Test: [{a:1}] | .[] | .a=999"""
        program = '[{a:1}] | .[] | .a=999'
        input_json = 'null'
        expected_outputs = ['{"a": 999}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_297(self, jq_binary):
        """Test: [][.]"""
        program = '[][.]'
        input_json = '1000000000000000000'
        expected_outputs = ['null']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_303(self, jq_binary):
        """Test: [.[]|arrays]"""
        program = '[.[]|arrays]'
        input_json = '[1,2,"foo",[],[3,[]],{},true,false,null]'
        expected_outputs = ['[[],[3,[]]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_304(self, jq_binary):
        """Test: [.[]|objects]"""
        program = '[.[]|objects]'
        input_json = '[1,2,"foo",[],[3,[]],{},true,false,null]'
        expected_outputs = ['[{}]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_305(self, jq_binary):
        """Test: [.[]|iterables]"""
        program = '[.[]|iterables]'
        input_json = '[1,2,"foo",[],[3,[]],{},true,false,null]'
        expected_outputs = ['[[],[3,[]],{}]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_306(self, jq_binary):
        """Test: [.[]|scalars]"""
        program = '[.[]|scalars]'
        input_json = '[1,2,"foo",[],[3,[]],{},true,false,null]'
        expected_outputs = ['[1,2,"foo",true,false,null]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_307(self, jq_binary):
        """Test: [.[]|values]"""
        program = '[.[]|values]'
        input_json = '[1,2,"foo",[],[3,[]],{},true,false,null]'
        expected_outputs = ['[1,2,"foo",[],[3,[]],{},true,false]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_308(self, jq_binary):
        """Test: [.[]|booleans]"""
        program = '[.[]|booleans]'
        input_json = '[1,2,"foo",[],[3,[]],{},true,false,null]'
        expected_outputs = ['[true,false]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_309(self, jq_binary):
        """Test: [.[]|nulls]"""
        program = '[.[]|nulls]'
        input_json = '[1,2,"foo",[],[3,[]],{},true,false,null]'
        expected_outputs = ['[null]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_327(self, jq_binary):
        """Test: .[] | join(\",\")"""
        program = '.[] | join(",")'
        input_json = '[[], [null], [null,null], [null,null,null]]'
        expected_outputs = ['""', '""', '","', '",,"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_328(self, jq_binary):
        """Test: .[] | join(\",\")"""
        program = '.[] | join(",")'
        input_json = '[["a",null], [null,"a"]]'
        expected_outputs = ['"a,"', '",a"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_337(self, jq_binary):
        """Test: [range(-52;52;1)] as $powers | [$powers[]|pow(2;.)|log2|round] == $powers"""
        program = '[range(-52;52;1)] as $powers | [$powers[]|pow(2;.)|log2|round] == $powers'
        input_json = 'null'
        expected_outputs = ['true']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_363(self, jq_binary):
        """Test: .[] as $n | $n+0 | [., tostring, . == $n]"""
        program = '.[] as $n | $n+0 | [., tostring, . == $n]'
        input_json = '[-9007199254740993, -9007199254740992, 9007199254740992, 9007199254740993, 13911860366432393]'
        expected_outputs = ['[-9007199254740992,"-9007199254740992",true]', '[-9007199254740992,"-9007199254740992",true]', '[9007199254740992,"9007199254740992",true]', '[9007199254740992,"9007199254740992",true]', '[13911860366432392,"13911860366432392",true]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_369(self, jq_binary):
        """Test: [ label $if | range(10) | ., (select(. == 5) | break $if) ]"""
        program = '[ label $if | range(10) | ., (select(. == 5) | break $if) ]'
        input_json = 'null'
        expected_outputs = ['[0,1,2,3,4,5]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_370(self, jq_binary):
        """Test: reduce .[] as $then (4 as $else | $else; . as $elif | . + $then * $elif)"""
        program = 'reduce .[] as $then (4 as $else | $else; . as $elif | . + $then * $elif)'
        input_json = '[1,2,3]'
        expected_outputs = ['96']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_372(self, jq_binary):
        """Test: [ foreach .[] as $try (1 as $catch | $catch - 1; . + $try; .) ]"""
        program = '[ foreach .[] as $try (1 as $catch | $catch - 1; . + $try; .) ]'
        input_json = '[10,9,8,7]'
        expected_outputs = ['[10,19,27,34]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_380(self, jq_binary):
        """Test: .[]|(try (if .==\"hi\" then . else error end) catch empty) | \"\\(.) there!\""""
        program = '.[]|(try (if .=="hi" then . else error end) catch empty) | "\\(.) there!"'
        input_json = '["hi","ho"]'
        expected_outputs = ['"hi there!"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_381(self, jq_binary):
        """Test: try ([\"hi\",\"ho\"]|.[]|(try . catch (if .==\"ho\" then \"BROKEN\"|error else empty end..."""
        program = 'try (["hi","ho"]|.[]|(try . catch (if .=="ho" then "BROKEN"|error else empty end)) | if .=="ho" then error else "\\(.) there!" end) catch "caught outside \\(.)"'
        input_json = 'null'
        expected_outputs = ['"hi there!"', '"caught outside ho"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_382(self, jq_binary):
        """Test: .[]|(try . catch (if .==\"ho\" then \"BROKEN\"|error else empty end)) | if .==\"ho\" t..."""
        program = '.[]|(try . catch (if .=="ho" then "BROKEN"|error else empty end)) | if .=="ho" then error else "\\(.) there!" end'
        input_json = '["hi","ho"]'
        expected_outputs = ['"hi there!"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_389(self, jq_binary):
        """Test: .[] |= try tonumber"""
        program = '.[] |= try tonumber'
        input_json = '["1", "2a", "3", 4]'
        expected_outputs = ['[1, 3, 4]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_395(self, jq_binary):
        """Test: [walk(.,1)]"""
        program = '[walk(.,1)]'
        input_json = '{"x":0}'
        expected_outputs = ['[{"x":0},1]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_397(self, jq_binary):
        """Test: [range(10)] | .[1.2:3.5]"""
        program = '[range(10)] | .[1.2:3.5]'
        input_json = 'null'
        expected_outputs = ['[1,2,3]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_398(self, jq_binary):
        """Test: [range(10)] | .[1.5:3.5]"""
        program = '[range(10)] | .[1.5:3.5]'
        input_json = 'null'
        expected_outputs = ['[1,2,3]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_399(self, jq_binary):
        """Test: [range(10)] | .[1.7:3.5]"""
        program = '[range(10)] | .[1.7:3.5]'
        input_json = 'null'
        expected_outputs = ['[1,2,3]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_400(self, jq_binary):
        """Test: [range(10)] | .[1.7:4294967295]"""
        program = '[range(10)] | .[1.7:4294967295]'
        input_json = 'null'
        expected_outputs = ['[1,2,3,4,5,6,7,8,9]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_401(self, jq_binary):
        """Test: [range(10)] | .[1.7:-4294967296]"""
        program = '[range(10)] | .[1.7:-4294967296]'
        input_json = 'null'
        expected_outputs = ['[]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_402(self, jq_binary):
        """Test: [[range(10)] | .[1.1,1.5,1.7]]"""
        program = '[[range(10)] | .[1.1,1.5,1.7]]'
        input_json = 'null'
        expected_outputs = ['[1,1,1]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_403(self, jq_binary):
        """Test: [range(5)] | .[1.1] = 5"""
        program = '[range(5)] | .[1.1] = 5'
        input_json = 'null'
        expected_outputs = ['[0,5,2,3,4]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_404(self, jq_binary):
        """Test: [range(3)] | .[nan:1]"""
        program = '[range(3)] | .[nan:1]'
        input_json = 'null'
        expected_outputs = ['[0]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_405(self, jq_binary):
        """Test: [range(3)] | .[1:nan]"""
        program = '[range(3)] | .[1:nan]'
        input_json = 'null'
        expected_outputs = ['[1,2]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_array_406(self, jq_binary):
        """Test: [range(3)] | .[nan]"""
        program = '[range(3)] | .[nan]'
        input_json = 'null'
        expected_outputs = ['null']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

class TestBasic:
    """Basic tests - 2 cases."""

    def test_basic_9(self, jq_binary):
        """Test: ."""
        program = '.'
        input_json = '\ufeff"byte order mark"'
        expected_outputs = ['"byte order mark"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_basic_11(self, jq_binary):
        """Test: ."""
        program = '.'
        input_json = '"Aa\\r\\n\\t\\b\\f\\u03bc"'
        expected_outputs = ['"Aa\\u000d\\u000a\\u0009\\u0008\\u000c\\u03bc"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

class TestBuiltinFunctions:
    """Builtin Functions tests - 78 cases."""

    def test_builtin_functions_69(self, jq_binary):
        """Test: first(1,error(\"foo\"))"""
        program = 'first(1,error("foo"))'
        input_json = 'null'
        expected_outputs = ['1']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_75(self, jq_binary):
        """Test: join(\",\",\"/\")"""
        program = 'join(",","/")'
        input_json = '["a","b","c","d"]'
        expected_outputs = ['"a,b,c,d"', '"a/b/c/d"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_77(self, jq_binary):
        """Test: flatten(3,2,1)"""
        program = 'flatten(3,2,1)'
        input_json = '[0, [1], [[2]], [[[3]]]]'
        expected_outputs = ['[0,1,2,3]', '[0,1,2,[3]]', '[0,1,[2],[[3]]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_82(self, jq_binary):
        """Test: reduce range(65540;65536;-1) as $i ([]; .[$i] = $i)|.[65536:]"""
        program = 'reduce range(65540;65536;-1) as $i ([]; .[$i] = $i)|.[65536:]'
        input_json = 'null'
        expected_outputs = ['[null,65537,65538,65539,65540]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_119(self, jq_binary):
        """Test: 1 + tonumber + (\"10\" | tonumber)"""
        program = '1 + tonumber + ("10" | tonumber)'
        input_json = '4'
        expected_outputs = ['15']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_122(self, jq_binary):
        """Test: utf8bytelength"""
        program = 'utf8bytelength'
        input_json = '"asdf\\u03bc"'
        expected_outputs = ['6']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_124(self, jq_binary):
        """Test: map(keys)"""
        program = 'map(keys)'
        input_json = '[{}, {"abcd":1,"abc":2,"abcde":3}, {"x":1, "z": 3, "y":2}]'
        expected_outputs = ['[[], ["abc","abcd","abcde"], ["x","y","z"]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_126(self, jq_binary):
        """Test: map(add)"""
        program = 'map(add)'
        input_json = '[[], [1,2,3], ["a","b","c"], [[3],[4,5],[6]], [{"a":1}, {"b":2}, {"a":3}]]'
        expected_outputs = ['[null, 6, "abc", [3,4,5,6], {"a":3, "b": 2}]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_127(self, jq_binary):
        """Test: map_values(.+1)"""
        program = 'map_values(.+1)'
        input_json = '[0,1,2]'
        expected_outputs = ['[1,2,3]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_140(self, jq_binary):
        """Test: (add / length) as $m | map((. - $m) as $d | $d * $d) | add / length | sqrt"""
        program = '(add / length) as $m | map((. - $m) as $d | $d * $d) | add / length | sqrt'
        input_json = '[2,4,4,4,5,5,7,9]'
        expected_outputs = ['2']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_141(self, jq_binary):
        """Test: atan * 4 * 1000000|floor / 1000000"""
        program = 'atan * 4 * 1000000|floor / 1000000'
        input_json = '1'
        expected_outputs = ['3.141592']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_152(self, jq_binary):
        """Test: reduce [[1,2,10], [3,4,10]][] as [$i,$j] (0; . + $i * $j)"""
        program = 'reduce [[1,2,10], [3,4,10]][] as [$i,$j] (0; . + $i * $j)'
        input_json = 'null'
        expected_outputs = ['14']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_153(self, jq_binary):
        """Test: reduce . as $n (.; .)"""
        program = 'reduce . as $n (.; .)'
        input_json = 'null'
        expected_outputs = ['null']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_187(self, jq_binary):
        """Test: try path(.a | map(select(.b == 0))) catch ."""
        program = 'try path(.a | map(select(.b == 0))) catch .'
        input_json = '{"a":[{"b":0}]}'
        expected_outputs = ['"Invalid path expression with result [{\\"b\\":0}]"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_188(self, jq_binary):
        """Test: try path(.a | map(select(.b == 0)) | .[0]) catch ."""
        program = 'try path(.a | map(select(.b == 0)) | .[0]) catch .'
        input_json = '{"a":[{"b":0}]}'
        expected_outputs = ['"Invalid path expression near attempt to access element 0 of [{\\"b\\":0}]"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_189(self, jq_binary):
        """Test: try path(.a | map(select(.b == 0)) | .c) catch ."""
        program = 'try path(.a | map(select(.b == 0)) | .c) catch .'
        input_json = '{"a":[{"b":0}]}'
        expected_outputs = ['"Invalid path expression near attempt to access element \\"c\\" of [{\\"b\\":0}]"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_194(self, jq_binary):
        """Test: map(getpath([2])), map(setpath([2]; 42)), map(delpaths([[2]]))"""
        program = 'map(getpath([2])), map(setpath([2]; 42)), map(delpaths([[2]]))'
        input_json = '[[0], [0,1], [0,1,2]]'
        expected_outputs = ['[null, null, 2]', '[[0,null,42], [0,1,42], [0,1,42]]', '[[0], [0,1], [0,1]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_195(self, jq_binary):
        """Test: map(delpaths([[0,\"foo\"]]))"""
        program = 'map(delpaths([[0,"foo"]]))'
        input_json = '[[{"foo":2, "x":1}], [{"bar":2}]]'
        expected_outputs = ['[[{"x":1}], [{"bar":2}]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_203(self, jq_binary):
        """Test: pick(first)"""
        program = 'pick(first)'
        input_json = '[1,2]'
        expected_outputs = ['[1]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_204(self, jq_binary):
        """Test: pick(first|first)"""
        program = 'pick(first|first)'
        input_json = '[[10,20],30]'
        expected_outputs = ['[[10]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_205(self, jq_binary):
        """Test: try pick(last) catch ."""
        program = 'try pick(last) catch .'
        input_json = '[1,2]'
        expected_outputs = ['"Out of bounds negative array index"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_220(self, jq_binary):
        """Test: try ((map(select(.a == 1))[].b) = 10) catch ."""
        program = 'try ((map(select(.a == 1))[].b) = 10) catch .'
        input_json = '[{"a":0},{"a":1}]'
        expected_outputs = ['"Invalid path expression near attempt to iterate through [{\\"a\\":1}]"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_221(self, jq_binary):
        """Test: try ((map(select(.a == 1))[].a) |= .+1) catch ."""
        program = 'try ((map(select(.a == 1))[].a) |= .+1) catch .'
        input_json = '[{"a":0},{"a":1}]'
        expected_outputs = ['"Invalid path expression near attempt to iterate through [{\\"a\\":1}]"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_223(self, jq_binary):
        """Test: try (def x: reverse; x=10) catch ."""
        program = 'try (def x: reverse; x=10) catch .'
        input_json = '[0,1,2]'
        expected_outputs = ['"Invalid path expression with result [2,1,0]"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_260(self, jq_binary):
        """Test: split(\"\")"""
        program = 'split("")'
        input_json = '"abc"'
        expected_outputs = ['["a","b","c"]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_265(self, jq_binary):
        """Test: indices(1)"""
        program = 'indices(1)'
        input_json = '[0,1,1,2,3,4,1,5]'
        expected_outputs = ['[1,2,6]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_266(self, jq_binary):
        """Test: indices([1,2])"""
        program = 'indices([1,2])'
        input_json = '[0,1,2,3,1,4,2,5,1,2,6,7]'
        expected_outputs = ['[1,8]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_267(self, jq_binary):
        """Test: indices([1,2])"""
        program = 'indices([1,2])'
        input_json = '[1]'
        expected_outputs = ['[]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_268(self, jq_binary):
        """Test: indices(\", \")"""
        program = 'indices(", ")'
        input_json = '"a,b, cd,e, fgh, ijkl"'
        expected_outputs = ['[3,9,14]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_276(self, jq_binary):
        """Test: map(.[1] as $needle | .[0] | contains($needle))"""
        program = 'map(.[1] as $needle | .[0] | contains($needle))'
        input_json = '[[[],[]], [[1,2,3], [1,2]], [[1,2,3], [3,1]], [[1,2,3], [4]], [[1,2,3], [1,4]]]'
        expected_outputs = ['[true, true, true, false, false]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_277(self, jq_binary):
        """Test: map(.[1] as $needle | .[0] | contains($needle))"""
        program = 'map(.[1] as $needle | .[0] | contains($needle))'
        input_json = '[[["foobar", "foobaz"], ["baz", "bar"]], [["foobar", "foobaz"], ["foo"]], [["foobar", "foobaz"], ["blap"]]]'
        expected_outputs = ['[true, true, false]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_279(self, jq_binary):
        """Test: {foo: {baz: 12, blap: {bar: 13}}, bar: 14} | contains({bar: 14, foo: {blap: {}}}..."""
        program = '{foo: {baz: 12, blap: {bar: 13}}, bar: 14} | contains({bar: 14, foo: {blap: {}}})'
        input_json = '{}'
        expected_outputs = ['true']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_280(self, jq_binary):
        """Test: {foo: {baz: 12, blap: {bar: 13}}, bar: 14} | contains({bar: 14, foo: {blap: {bar..."""
        program = '{foo: {baz: 12, blap: {bar: 13}}, bar: 14} | contains({bar: 14, foo: {blap: {bar: 14}}})'
        input_json = '{}'
        expected_outputs = ['false']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_281(self, jq_binary):
        """Test: sort"""
        program = 'sort'
        input_json = '[42,[2,5,3,11],10,{"a":42,"b":2},{"a":42},true,2,[2,6],"hello",null,[2,5,6],{"a":[],"b":1},"abc","ab",[3,10],{},false,"abcd",null]'
        expected_outputs = ['[null,null,false,true,2,10,42,"ab","abc","abcd","hello",[2,5,3,11],[2,5,6],[2,6],[3,10],{},{"a":42},{"a":42,"b":2},{"a":[],"b":1}]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_282(self, jq_binary):
        """Test: (sort_by(.b) | sort_by(.a)), sort_by(.a, .b), sort_by(.b, .c), group_by(.b), gro..."""
        program = '(sort_by(.b) | sort_by(.a)), sort_by(.a, .b), sort_by(.b, .c), group_by(.b), group_by(.a + .b - .c == 2)'
        input_json = '[{"a": 1, "b": 4, "c": 14}, {"a": 4, "b": 1, "c": 3}, {"a": 1, "b": 4, "c": 3}, {"a": 0, "b": 2, "c": 43}]'
        expected_outputs = ['[{"a": 0, "b": 2, "c": 43}, {"a": 1, "b": 4, "c": 14}, {"a": 1, "b": 4, "c": 3}, {"a": 4, "b": 1, "c": 3}]', '[{"a": 0, "b": 2, "c": 43}, {"a": 1, "b": 4, "c": 14}, {"a": 1, "b": 4, "c": 3}, {"a": 4, "b": 1, "c": 3}]', '[{"a": 4, "b": 1, "c": 3}, {"a": 0, "b": 2, "c": 43}, {"a": 1, "b": 4, "c": 3}, {"a": 1, "b": 4, "c": 14}]', '[[{"a": 4, "b": 1, "c": 3}], [{"a": 0, "b": 2, "c": 43}], [{"a": 1, "b": 4, "c": 14}, {"a": 1, "b": 4, "c": 3}]]', '[[{"a": 1, "b": 4, "c": 14}, {"a": 0, "b": 2, "c": 43}], [{"a": 4, "b": 1, "c": 3}, {"a": 1, "b": 4, "c": 3}]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_283(self, jq_binary):
        """Test: unique"""
        program = 'unique'
        input_json = '[1,2,5,3,5,3,1,3]'
        expected_outputs = ['[1,2,3,5]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_284(self, jq_binary):
        """Test: unique"""
        program = 'unique'
        input_json = '[]'
        expected_outputs = ['[]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_293(self, jq_binary):
        """Test: map(has(\"foo\"))"""
        program = 'map(has("foo"))'
        input_json = '[{"foo": 42}, {}]'
        expected_outputs = ['[true, false]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_294(self, jq_binary):
        """Test: map(has(2))"""
        program = 'map(has(2))'
        input_json = '[[0,1], ["a","b","c"]]'
        expected_outputs = ['[false, true]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_296(self, jq_binary):
        """Test: keys"""
        program = 'keys'
        input_json = '[42,3,35]'
        expected_outputs = ['[0,1,2]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_298(self, jq_binary):
        """Test: map([1,2][0:.])"""
        program = 'map([1,2][0:.])'
        input_json = '[-1, 1, 2, 3, 1000000000000000000]'
        expected_outputs = ['[[1], [1], [1,2], [1,2], [1,2]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_310(self, jq_binary):
        """Test: flatten"""
        program = 'flatten'
        input_json = '[0, [1], [[2]], [[[3]]]]'
        expected_outputs = ['[0, 1, 2, 3]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_311(self, jq_binary):
        """Test: flatten(0)"""
        program = 'flatten(0)'
        input_json = '[0, [1], [[2]], [[[3]]]]'
        expected_outputs = ['[0, [1], [[2]], [[[3]]]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_312(self, jq_binary):
        """Test: flatten(2)"""
        program = 'flatten(2)'
        input_json = '[0, [1], [[2]], [[[3]]]]'
        expected_outputs = ['[0, 1, 2, [3]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_313(self, jq_binary):
        """Test: flatten(2)"""
        program = 'flatten(2)'
        input_json = '[0, [1, [2]], [1, [[3], 2]]]'
        expected_outputs = ['[0, 1, 2, 1, [3], 2]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_314(self, jq_binary):
        """Test: try flatten(-1) catch ."""
        program = 'try flatten(-1) catch .'
        input_json = '[0, [1], [[2]], [[[3]]]]'
        expected_outputs = ['"flatten depth must not be negative"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_317(self, jq_binary):
        """Test: ascii_upcase"""
        program = 'ascii_upcase'
        input_json = '"useful but not for é"'
        expected_outputs = ['"USEFUL BUT NOT FOR é"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_326(self, jq_binary):
        """Test: join(\",\")"""
        program = 'join(",")'
        input_json = '["1",2,true,false,3.4]'
        expected_outputs = ['"1,2,true,false,3.4"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_329(self, jq_binary):
        """Test: try join(\",\") catch ."""
        program = 'try join(",") catch .'
        input_json = '["1","2",{"a":{"b":{"c":33}}}]'
        expected_outputs = ['"string (\\"1,2,\\") and object ({\\"a\\":{\\"b\\":{...) cannot be added"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_330(self, jq_binary):
        """Test: try join(\",\") catch ."""
        program = 'try join(",") catch .'
        input_json = '["1","2",[3,4,5]]'
        expected_outputs = ['"string (\\"1,2,\\") and array ([3,4,5]) cannot be added"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_331(self, jq_binary):
        """Test: {if:0,and:1,or:2,then:3,else:4,elif:5,end:6,as:7,def:8,reduce:9,foreach:10,try:1..."""
        program = '{if:0,and:1,or:2,then:3,else:4,elif:5,end:6,as:7,def:8,reduce:9,foreach:10,try:11,catch:12,label:13,import:14,include:15,module:16}'
        input_json = 'null'
        expected_outputs = ['{"if":0,"and":1,"or":2,"then":3,"else":4,"elif":5,"end":6,"as":7,"def":8,"reduce":9,"foreach":10,"try":11,"catch":12,"label":13,"import":14,"include":15,"module":16}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_338(self, jq_binary):
        """Test: INDEX(range(5)|[., \"foo\\(.)\"]; .[0])"""
        program = 'INDEX(range(5)|[., "foo\\(.)"]; .[0])'
        input_json = 'null'
        expected_outputs = ['{"0":[0,"foo0"],"1":[1,"foo1"],"2":[2,"foo2"],"3":[3,"foo3"],"4":[4,"foo4"]}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_339(self, jq_binary):
        """Test: JOIN({\"0\":[0,\"abc\"],\"1\":[1,\"bcd\"],\"2\":[2,\"def\"],\"3\":[3,\"efg\"],\"4\":[4,\"fgh\"]}; .[..."""
        program = 'JOIN({"0":[0,"abc"],"1":[1,"bcd"],"2":[2,"def"],"3":[3,"efg"],"4":[4,"fgh"]}; .[0]|tostring)'
        input_json = '[[5,"foo"],[3,"bar"],[1,"foobar"]]'
        expected_outputs = ['[[[5,"foo"],null],[[3,"bar"],[3,"efg"]],[[1,"foobar"],[1,"bcd"]]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_340(self, jq_binary):
        """Test: range(5;10)|IN(range(10))"""
        program = 'range(5;10)|IN(range(10))'
        input_json = 'null'
        expected_outputs = ['true', 'true', 'true', 'true', 'true']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_341(self, jq_binary):
        """Test: range(5;13)|IN(range(0;10;3))"""
        program = 'range(5;13)|IN(range(0;10;3))'
        input_json = 'null'
        expected_outputs = ['false', 'true', 'false', 'false', 'true', 'false', 'false', 'false']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_342(self, jq_binary):
        """Test: range(10;12)|IN(range(10))"""
        program = 'range(10;12)|IN(range(10))'
        input_json = 'null'
        expected_outputs = ['false', 'false']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_343(self, jq_binary):
        """Test: IN(range(10;20); range(10))"""
        program = 'IN(range(10;20); range(10))'
        input_json = 'null'
        expected_outputs = ['false']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_344(self, jq_binary):
        """Test: IN(range(5;20); range(10))"""
        program = 'IN(range(5;20); range(10))'
        input_json = 'null'
        expected_outputs = ['true']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_346(self, jq_binary):
        """Test: (.. | select(type == \"object\" and has(\"b\") and (.b | type) == \"array\")|.b) |= .[..."""
        program = '(.. | select(type == "object" and has("b") and (.b | type) == "array")|.b) |= .[0]'
        input_json = '{"a": {"b": [1, {"b": 3}]}}'
        expected_outputs = ['{"a": {"b": 1}}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_348(self, jq_binary):
        """Test: isempty(range(3))"""
        program = 'isempty(range(3))'
        input_json = 'null'
        expected_outputs = ['false']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_350(self, jq_binary):
        """Test: index(\"\")"""
        program = 'index("")'
        input_json = '""'
        expected_outputs = ['null']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_351(self, jq_binary):
        """Test: builtins|length > 10"""
        program = 'builtins|length > 10'
        input_json = 'null'
        expected_outputs = ['true']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_353(self, jq_binary):
        """Test: all(builtins[] / \"/\"; .[1]|tonumber >= 0)"""
        program = 'all(builtins[] / "/"; .[1]|tonumber >= 0)'
        input_json = 'null'
        expected_outputs = ['true']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_355(self, jq_binary):
        """Test: map(. == 1)"""
        program = 'map(. == 1)'
        input_json = '[1, 1.0, 1.000, 100e-2, 1e+0, 0.0001e4]'
        expected_outputs = ['[true, true, true, true, true, true]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_356(self, jq_binary):
        """Test: .[0] | tostring"""
        program = '.[0] | tostring'
        input_json = '[13911860366432393]'
        expected_outputs = ['"13911860366432393"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_365(self, jq_binary):
        """Test: map(abs)"""
        program = 'map(abs)'
        input_json = '[-0, 0, -10, -1.1]'
        expected_outputs = ['[0,0,10,1.1]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_366(self, jq_binary):
        """Test: map(fabs == length) | unique"""
        program = 'map(fabs == length) | unique'
        input_json = '[-10, -1.1, -1e-1, 1000000000000000002]'
        expected_outputs = ['[true]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_367(self, jq_binary):
        """Test: map(abs)"""
        program = 'map(abs)'
        input_json = '[0.1,1000000000000000002]'
        expected_outputs = ['[1e-1, 1000000000000000002]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_371(self, jq_binary):
        """Test: 1 as $foreach | 2 as $and | 3 as $or | { $foreach, $and, $or, a }"""
        program = '1 as $foreach | 2 as $and | 3 as $or | { $foreach, $and, $or, a }'
        input_json = '{"a":4,"b":5}'
        expected_outputs = ['{"foreach":1,"and":2,"or":3,"a":4}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_385(self, jq_binary):
        """Test: first(.?,.?)"""
        program = 'first(.?,.?)'
        input_json = 'null'
        expected_outputs = ['null']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_390(self, jq_binary):
        """Test: any(keys[]|tostring?;true)"""
        program = 'any(keys[]|tostring?;true)'
        input_json = '{"a":"1","b":"2","c":"3"}'
        expected_outputs = ['true']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_391(self, jq_binary):
        """Test: implode|explode"""
        program = 'implode|explode'
        input_json = '[-1,0,1,2,3,1114111,1114112,55295,55296,57343,57344,1.1,1.9]'
        expected_outputs = ['[65533,0,1,2,3,1114111,65533,55295,65533,65533,57344,1,1]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_392(self, jq_binary):
        """Test: map(try implode catch .)"""
        program = 'map(try implode catch .)'
        input_json = '[123,["a"],[nan]]'
        expected_outputs = ['["implode input must be an array","string (\\"a\\") can\'t be imploded, unicode codepoint needs to be numeric","number (null) can\'t be imploded, unicode codepoint needs to be numeric"]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_396(self, jq_binary):
        """Test: walk(select(IN({}, []) | not))"""
        program = 'walk(select(IN({}, []) | not))'
        input_json = '{"a":1,"b":[]}'
        expected_outputs = ['{"a":1}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_407(self, jq_binary):
        """Test: try ([range(3)] | .[nan] = 9) catch ."""
        program = 'try ([range(3)] | .[nan] = 9) catch .'
        input_json = 'null'
        expected_outputs = ['"Cannot set array element at NaN index"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_409(self, jq_binary):
        """Test: try ([range(10)] | .[1.5:3.5] = [\"xyz\"]) catch ."""
        program = 'try ([range(10)] | .[1.5:3.5] = ["xyz"]) catch .'
        input_json = 'null'
        expected_outputs = ['[0,"xyz",4,5,6,7,8,9]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_412(self, jq_binary):
        """Test: try ltrimstr(1) catch \"x\", try rtrimstr(1) catch \"x\" | \"ok\""""
        program = 'try ltrimstr(1) catch "x", try rtrimstr(1) catch "x" | "ok"'
        input_json = '"hi"'
        expected_outputs = ['"ok"', '"ok"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_builtin_functions_413(self, jq_binary):
        """Test: try ltrimstr(\"x\") catch \"x\", try rtrimstr(\"x\") catch \"x\" | \"ok\""""
        program = 'try ltrimstr("x") catch "x", try rtrimstr("x") catch "x" | "ok"'
        input_json = '{"hey":[]}'
        expected_outputs = ['"ok"', '"ok"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

class TestErrorHandling:
    """Error Handling tests - 4 cases."""

    def test_error_handling_198(self, jq_binary):
        """Test: try delpaths(0) catch ."""
        program = 'try delpaths(0) catch .'
        input_json = '{}'
        expected_outputs = ['"Paths must be specified as an array"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_error_handling_324(self, jq_binary):
        """Test: try mktime catch ."""
        program = 'try mktime catch .'
        input_json = '["a",1,2,3,4,5,6,7]'
        expected_outputs = ['"mktime requires parsed datetime inputs"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_error_handling_377(self, jq_binary):
        """Test: try input catch ."""
        program = 'try input catch .'
        input_json = 'null'
        expected_outputs = ['"break"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_error_handling_411(self, jq_binary):
        """Test: try [\"ok\", setpath([1]; 1)] catch [\"ko\", .]"""
        program = 'try ["ok", setpath([1]; 1)] catch ["ko", .]'
        input_json = '{"hi":"hello"}'
        expected_outputs = ['["ko","Cannot index object with number"]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

class TestFormat:
    """Format tests - 5 cases."""

    def test_format_13(self, jq_binary):
        """Test: @text,@json,([1,.]|@csv,@tsv),@html,@uri,@sh,(@base64|.,@base64d)"""
        program = '@text,@json,([1,.]|@csv,@tsv),@html,@uri,@sh,(@base64|.,@base64d)'
        input_json = '"!()<>&\'\\"\\t"'
        expected_outputs = ['"!()<>&\'\\"\\t"', '"\\"!()<>&\'\\\\\\"\\\\t\\""', '"1,\\"!()<>&\'\\"\\"\\t\\""', '"1\\t!()<>&\'\\"\\\\t"', '"!()&lt;&gt;&amp;&apos;&quot;\\t"', '"%21%28%29%3C%3E%26%27%22%09"', '"\'!()<>&\'\\\\\'\'\\"\\t\'"', '"ISgpPD4mJyIJ"', '"!()<>&\'\\"\\t"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_format_14(self, jq_binary):
        """Test: @base64"""
        program = '@base64'
        input_json = '"foóbar\\n"'
        expected_outputs = ['"Zm/Ds2Jhcgo="']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_format_15(self, jq_binary):
        """Test: @base64d"""
        program = '@base64d'
        input_json = '"Zm/Ds2Jhcgo="'
        expected_outputs = ['"foóbar\\n"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_format_16(self, jq_binary):
        """Test: @uri"""
        program = '@uri'
        input_json = '"\\u03bc"'
        expected_outputs = ['"%CE%BC"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_format_17(self, jq_binary):
        """Test: @html \"<b>\\(.)</b>\""""
        program = '@html "<b>\\(.)</b>"'
        input_json = '"<script>hax</script>"'
        expected_outputs = ['"<b>&lt;script&gt;hax&lt;/script&gt;</b>"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

class TestOperators:
    """Operators tests - 62 cases."""

    def test_operators_5(self, jq_binary):
        """Test: -1"""
        program = '-1'
        input_json = 'null'
        expected_outputs = ['-1']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_8(self, jq_binary):
        """Test: {x: -1}"""
        program = '{x: -1}'
        input_json = 'null'
        expected_outputs = ['{"x": -1}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_12(self, jq_binary):
        """Test: \"inter\\(\"pol\" + \"ation\")\""""
        program = '"inter\\("pol" + "ation")"'
        input_json = 'null'
        expected_outputs = ['"interpolation"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_21(self, jq_binary):
        """Test: {\"a\",b,\"a$\\(1+1)\"}"""
        program = '{"a",b,"a$\\(1+1)"}'
        input_json = '{"a":1, "b":2, "c":3, "a$2":4}'
        expected_outputs = ['{"a":1, "b":2, "a$2":4}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_28(self, jq_binary):
        """Test: .e0, .E1, .E-1, .E+1"""
        program = '.e0, .E1, .E-1, .E+1'
        input_json = '{"e0": 1, "E1": 2, "E": 3}'
        expected_outputs = ['1', '2', '2', '4']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_35(self, jq_binary):
        """Test: try (.foo[-1] = 0) catch ."""
        program = 'try (.foo[-1] = 0) catch .'
        input_json = 'null'
        expected_outputs = ['"Out of bounds negative array index"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_36(self, jq_binary):
        """Test: try (.foo[-2] = 0) catch ."""
        program = 'try (.foo[-2] = 0) catch .'
        input_json = 'null'
        expected_outputs = ['"Out of bounds negative array index"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_37(self, jq_binary):
        """Test: .[-1] = 5"""
        program = '.[-1] = 5'
        input_json = '[0,1,2]'
        expected_outputs = ['[0,1,5]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_38(self, jq_binary):
        """Test: .[-2] = 5"""
        program = '.[-2] = 5'
        input_json = '[0,1,2]'
        expected_outputs = ['[0,5,2]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_80(self, jq_binary):
        """Test: del(.[2:4],.[0],.[-2:])"""
        program = 'del(.[2:4],.[0],.[-2:])'
        input_json = '[0,1,2,3,4,5,6,7]'
        expected_outputs = ['[1,4,5]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_92(self, jq_binary):
        """Test: 1+1"""
        program = '1+1'
        input_json = 'null'
        expected_outputs = ['2']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_93(self, jq_binary):
        """Test: 1+1"""
        program = '1+1'
        input_json = '"wtasdf"'
        expected_outputs = ['2.0']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_94(self, jq_binary):
        """Test: 2-1"""
        program = '2-1'
        input_json = 'null'
        expected_outputs = ['1']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_95(self, jq_binary):
        """Test: 2-(-1)"""
        program = '2-(-1)'
        input_json = 'null'
        expected_outputs = ['3']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_96(self, jq_binary):
        """Test: 1e+0+0.001e3"""
        program = '1e+0+0.001e3'
        input_json = '"I wonder what this will be?"'
        expected_outputs = ['20e-1']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_97(self, jq_binary):
        """Test: .+4"""
        program = '.+4'
        input_json = '15'
        expected_outputs = ['19.0']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_98(self, jq_binary):
        """Test: .+null"""
        program = '.+null'
        input_json = '{"a":42}'
        expected_outputs = ['{"a":42}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_99(self, jq_binary):
        """Test: null+."""
        program = 'null+.'
        input_json = 'null'
        expected_outputs = ['null']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_100(self, jq_binary):
        """Test: .a+.b"""
        program = '.a+.b'
        input_json = '{"a":42}'
        expected_outputs = ['42']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_102(self, jq_binary):
        """Test: {\"a\":1} + {\"b\":2} + {\"c\":3}"""
        program = '{"a":1} + {"b":2} + {"c":3}'
        input_json = '"asdfasdf"'
        expected_outputs = ['{"a":1, "b":2, "c":3}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_103(self, jq_binary):
        """Test: \"asdf\" + \"jkl;\" + . + . + ."""
        program = '"asdf" + "jkl;" + . + . + .'
        input_json = '"some string"'
        expected_outputs = ['"asdfjkl;some stringsome stringsome string"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_104(self, jq_binary):
        """Test: \"\\u0000\\u0020\\u0000\" + ."""
        program = '"\\u0000\\u0020\\u0000" + .'
        input_json = '"\\u0000\\u0020\\u0000"'
        expected_outputs = ['"\\u0000 \\u0000\\u0000 \\u0000"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_105(self, jq_binary):
        """Test: 42 - ."""
        program = '42 - .'
        input_json = '11'
        expected_outputs = ['31']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_108(self, jq_binary):
        """Test: 1 + 2 * 2 + 10 / 2"""
        program = '1 + 2 * 2 + 10 / 2'
        input_json = 'null'
        expected_outputs = ['10']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_110(self, jq_binary):
        """Test: 1e-19 + 1e-20 - 5e-21"""
        program = '1e-19 + 1e-20 - 5e-21'
        input_json = 'null'
        expected_outputs = ['1.05e-19']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_111(self, jq_binary):
        """Test: 1 / 1e-17"""
        program = '1 / 1e-17'
        input_json = 'null'
        expected_outputs = ['1e+17']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_112(self, jq_binary):
        """Test: 9E999999999, 9999999999E999999990, 1E-999999999, 0.000000001E-999999990"""
        program = '9E999999999, 9999999999E999999990, 1E-999999999, 0.000000001E-999999990'
        input_json = 'null'
        expected_outputs = ['9E+999999999', '9.999999999E+999999999', '1E-999999999', '1E-999999999']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_113(self, jq_binary):
        """Test: 5E500000000 > 5E-5000000000, 10000E500000000 > 10000E-5000000000"""
        program = '5E500000000 > 5E-5000000000, 10000E500000000 > 10000E-5000000000'
        input_json = 'null'
        expected_outputs = ['true', 'true']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_114(self, jq_binary):
        """Test: (1e999999999, 10e999999999) > (1e-1147483646, 0.1e-1147483646)"""
        program = '(1e999999999, 10e999999999) > (1e-1147483646, 0.1e-1147483646)'
        input_json = 'null'
        expected_outputs = ['true', 'true', 'true', 'true']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_115(self, jq_binary):
        """Test: 25 % 7"""
        program = '25 % 7'
        input_json = 'null'
        expected_outputs = ['4']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_116(self, jq_binary):
        """Test: 49732 % 472"""
        program = '49732 % 472'
        input_json = 'null'
        expected_outputs = ['172']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_134(self, jq_binary):
        """Test: ([1,2] + [4,5])"""
        program = '([1,2] + [4,5])'
        input_json = '[1,2,3]'
        expected_outputs = ['[1,2,4,5]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_173(self, jq_binary):
        """Test: any(true, error; .)"""
        program = 'any(true, error; .)'
        input_json = '"badness"'
        expected_outputs = ['true']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_174(self, jq_binary):
        """Test: all(false, error; .)"""
        program = 'all(false, error; .)'
        input_json = '"badness"'
        expected_outputs = ['false']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_175(self, jq_binary):
        """Test: any(not)"""
        program = 'any(not)'
        input_json = '[]'
        expected_outputs = ['false']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_176(self, jq_binary):
        """Test: all(not)"""
        program = 'all(not)'
        input_json = '[]'
        expected_outputs = ['true']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_177(self, jq_binary):
        """Test: any(not)"""
        program = 'any(not)'
        input_json = '[false]'
        expected_outputs = ['true']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_178(self, jq_binary):
        """Test: all(not)"""
        program = 'all(not)'
        input_json = '[false]'
        expected_outputs = ['true']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_197(self, jq_binary):
        """Test: delpaths([[-200]])"""
        program = 'delpaths([[-200]])'
        input_json = '[1,2,3]'
        expected_outputs = ['[1,2,3]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_200(self, jq_binary):
        """Test: del(.[1], .[-6], .[2], .[-3:9])"""
        program = 'del(.[1], .[-6], .[2], .[-3:9])'
        input_json = '[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]'
        expected_outputs = ['[0, 3, 5, 6, 9]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_201(self, jq_binary):
        """Test: setpath([-1]; 1)"""
        program = 'setpath([-1]; 1)'
        input_json = '[0]'
        expected_outputs = ['[1]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_211(self, jq_binary):
        """Test: .foo += .foo"""
        program = '.foo += .foo'
        input_json = '{"foo":2}'
        expected_outputs = ['{"foo":4}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_299(self, jq_binary):
        """Test: {\"k\": {\"a\": 1, \"b\": 2}} * ."""
        program = '{"k": {"a": 1, "b": 2}} * .'
        input_json = '{"k": {"a": 0,"c": 3}}'
        expected_outputs = ['{"k": {"a": 0, "b": 2, "c": 3}}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_300(self, jq_binary):
        """Test: {\"k\": {\"a\": 1, \"b\": 2}, \"hello\": {\"x\": 1}} * ."""
        program = '{"k": {"a": 1, "b": 2}, "hello": {"x": 1}} * .'
        input_json = '{"k": {"a": 0,"c": 3}, "hello": 1}'
        expected_outputs = ['{"k": {"a": 0, "b": 2, "c": 3}, "hello": 1}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_301(self, jq_binary):
        """Test: {\"k\": {\"a\": 1, \"b\": 2}, \"hello\": 1} * ."""
        program = '{"k": {"a": 1, "b": 2}, "hello": 1} * .'
        input_json = '{"k": {"a": 0,"c": 3}, "hello": {"x": 1}}'
        expected_outputs = ['{"k": {"a": 0, "b": 2, "c": 3}, "hello": {"x": 1}}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_302(self, jq_binary):
        """Test: {\"a\": {\"b\": 1}, \"c\": {\"d\": 2}, \"e\": 5} * ."""
        program = '{"a": {"b": 1}, "c": {"d": 2}, "e": 5} * .'
        input_json = '{"a": {"b": 2}, "c": {"d": 3, "f": 9}}'
        expected_outputs = ['{"a": {"b": 2}, "c": {"d": 3, "f": 9}, "e": 5}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_319(self, jq_binary):
        """Test: strftime(\"%Y-%m-%dT%H:%M:%SZ\")"""
        program = 'strftime("%Y-%m-%dT%H:%M:%SZ")'
        input_json = '[2015,2,5,23,51,47,4,63]'
        expected_outputs = ['"2015-03-05T23:51:47Z"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_320(self, jq_binary):
        """Test: strftime(\"%A, %B %d, %Y\")"""
        program = 'strftime("%A, %B %d, %Y")'
        input_json = '1435677542.822351'
        expected_outputs = ['"Tuesday, June 30, 2015"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_322(self, jq_binary):
        """Test: try strftime(\"%Y-%m-%dT%H:%M:%SZ\") catch ."""
        program = 'try strftime("%Y-%m-%dT%H:%M:%SZ") catch .'
        input_json = '["a",1,2,3,4,5,6,7]'
        expected_outputs = ['"strftime/1 requires parsed datetime inputs"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_323(self, jq_binary):
        """Test: try strflocaltime(\"%Y-%m-%dT%H:%M:%SZ\") catch ."""
        program = 'try strflocaltime("%Y-%m-%dT%H:%M:%SZ") catch .'
        input_json = '["a",1,2,3,4,5,6,7]'
        expected_outputs = ['"strflocaltime/1 requires parsed datetime inputs"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_325(self, jq_binary):
        """Test: try -. catch ."""
        program = 'try -. catch .'
        input_json = '"very-long-string"'
        expected_outputs = ['"string (\\"very-long-...) cannot be negated"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_332(self, jq_binary):
        """Test: try (1/.) catch ."""
        program = 'try (1/.) catch .'
        input_json = '0'
        expected_outputs = ['"number (1) and number (0) cannot be divided because the divisor is zero"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_333(self, jq_binary):
        """Test: try (1/0) catch ."""
        program = 'try (1/0) catch .'
        input_json = '0'
        expected_outputs = ['"number (1) and number (0) cannot be divided because the divisor is zero"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_334(self, jq_binary):
        """Test: try (0/0) catch ."""
        program = 'try (0/0) catch .'
        input_json = '0'
        expected_outputs = ['"number (0) and number (0) cannot be divided because the divisor is zero"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_335(self, jq_binary):
        """Test: try (1%.) catch ."""
        program = 'try (1%.) catch .'
        input_json = '0'
        expected_outputs = ['"number (1) and number (0) cannot be divided (remainder) because the divisor is zero"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_336(self, jq_binary):
        """Test: try (1%0) catch ."""
        program = 'try (1%0) catch .'
        input_json = '0'
        expected_outputs = ['"number (1) and number (0) cannot be divided (remainder) because the divisor is zero"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_349(self, jq_binary):
        """Test: isempty(1,error(\"foo\"))"""
        program = 'isempty(1,error("foo"))'
        input_json = 'null'
        expected_outputs = ['false']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_358(self, jq_binary):
        """Test: 13911860366432393 == 13911860366432392"""
        program = '13911860366432393 == 13911860366432392'
        input_json = 'null'
        expected_outputs = ['false']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_359(self, jq_binary):
        """Test: . - 10"""
        program = '. - 10'
        input_json = '13911860366432393'
        expected_outputs = ['13911860366432382']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_360(self, jq_binary):
        """Test: .[0] - 10"""
        program = '.[0] - 10'
        input_json = '[13911860366432393]'
        expected_outputs = ['13911860366432382']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_361(self, jq_binary):
        """Test: .x - 10"""
        program = '.x - 10'
        input_json = '{"x":13911860366432393}'
        expected_outputs = ['13911860366432382']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_operators_383(self, jq_binary):
        """Test: try (try error catch \"inner catch \\(.)\") catch \"outer catch \\(.)\""""
        program = 'try (try error catch "inner catch \\(.)") catch "outer catch \\(.)"'
        input_json = '"foo"'
        expected_outputs = ['"inner catch foo"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

class TestOther:
    """Other tests - 39 cases."""

    def test_other_1(self, jq_binary):
        """Test: true"""
        program = 'true'
        input_json = 'null'
        expected_outputs = ['true']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_2(self, jq_binary):
        """Test: false"""
        program = 'false'
        input_json = 'null'
        expected_outputs = ['false']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_3(self, jq_binary):
        """Test: null"""
        program = 'null'
        input_json = '42'
        expected_outputs = ['null']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_4(self, jq_binary):
        """Test: 1"""
        program = '1'
        input_json = 'null'
        expected_outputs = ['1']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_6(self, jq_binary):
        """Test: {}"""
        program = '{}'
        input_json = 'null'
        expected_outputs = ['{}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_10(self, jq_binary):
        """Test: \"Aa\\r\\n\\t\\b\\f\\u03bc\""""
        program = '"Aa\\r\\n\\t\\b\\f\\u03bc"'
        input_json = 'null'
        expected_outputs = ['"Aa\\u000d\\u000a\\u0009\\u0008\\u000c\\u03bc"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_19(self, jq_binary):
        """Test: {a: 1}"""
        program = '{a: 1}'
        input_json = 'null'
        expected_outputs = ['{"a":1}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_20(self, jq_binary):
        """Test: {a,b,(.d):.a,e:.b}"""
        program = '{a,b,(.d):.a,e:.b}'
        input_json = '{"a":1, "b":2, "c":3, "d":"c"}'
        expected_outputs = ['{"a":1, "b":2, "c":1, "e":2}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_22(self, jq_binary):
        """Test: .foo"""
        program = '.foo'
        input_json = '{"foo": 42, "bar": 43}'
        expected_outputs = ['42']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_24(self, jq_binary):
        """Test: .foo.bar"""
        program = '.foo.bar'
        input_json = '{"foo": {"bar": 42}, "bar": "badvalue"}'
        expected_outputs = ['42']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_25(self, jq_binary):
        """Test: .foo_bar"""
        program = '.foo_bar'
        input_json = '{"foo_bar": 2}'
        expected_outputs = ['2']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_26(self, jq_binary):
        """Test: .[\"foo\"].bar"""
        program = '.["foo"].bar'
        input_json = '{"foo": {"bar": 42}, "bar": "badvalue"}'
        expected_outputs = ['42']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_27(self, jq_binary):
        """Test: .\"foo\".\"bar\""""
        program = '."foo"."bar"'
        input_json = '{"foo": {"bar": 20}}'
        expected_outputs = ['20']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_40(self, jq_binary):
        """Test: 1,1"""
        program = '1,1'
        input_json = '[]'
        expected_outputs = ['1', '1']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_41(self, jq_binary):
        """Test: 1,."""
        program = '1,.'
        input_json = '[]'
        expected_outputs = ['1', '[]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_81(self, jq_binary):
        """Test: .[2:4] = ([], [\"a\",\"b\"], [\"a\",\"b\",\"c\"])"""
        program = '.[2:4] = ([], ["a","b"], ["a","b","c"])'
        input_json = '[0,1,2,3,4,5,6,7]'
        expected_outputs = ['[0,1,4,5,6,7]', '[0,1,"a","b",4,5,6,7]', '[0,1,"a","b","c",4,5,6,7]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_135(self, jq_binary):
        """Test: true"""
        program = 'true'
        input_json = '[1]'
        expected_outputs = ['true']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_136(self, jq_binary):
        """Test: null,1,null"""
        program = 'null,1,null'
        input_json = '"hello"'
        expected_outputs = ['null', '1', 'null']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_184(self, jq_binary):
        """Test: path(.foo[0,1])"""
        program = 'path(.foo[0,1])'
        input_json = 'null'
        expected_outputs = ['["foo", 0]', '["foo", 1]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_186(self, jq_binary):
        """Test: path(.)"""
        program = 'path(.)'
        input_json = '42'
        expected_outputs = ['[]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_191(self, jq_binary):
        """Test: path(.a[path(.b)[0]])"""
        program = 'path(.a[path(.b)[0]])'
        input_json = '{"a":{"b":0}}'
        expected_outputs = ['["a","b"]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_202(self, jq_binary):
        """Test: pick(.a.b.c)"""
        program = 'pick(.a.b.c)'
        input_json = 'null'
        expected_outputs = ['{"a":{"b":{"c":null}}}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_206(self, jq_binary):
        """Test: .message = \"goodbye\""""
        program = '.message = "goodbye"'
        input_json = '{"message": "hello"}'
        expected_outputs = ['{"message": "goodbye"}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_207(self, jq_binary):
        """Test: .foo = .bar"""
        program = '.foo = .bar'
        input_json = '{"bar":42}'
        expected_outputs = ['{"foo":42, "bar":42}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_218(self, jq_binary):
        """Test: .[2][3] = 1"""
        program = '.[2][3] = 1'
        input_json = '[4]'
        expected_outputs = ['[4, null, [null, null, null, 1]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_219(self, jq_binary):
        """Test: .foo[2].bar = 1"""
        program = '.foo[2].bar = 1'
        input_json = '{"foo":[11], "bar":42}'
        expected_outputs = ['{"foo":[11,null,{"bar":1}], "bar":42}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_287(self, jq_binary):
        """Test: .foo[.baz]"""
        program = '.foo[.baz]'
        input_json = '{"foo":{"bar":4},"baz":"bar"}'
        expected_outputs = ['4']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_290(self, jq_binary):
        """Test: to_entries"""
        program = 'to_entries'
        input_json = '{"a": 1, "b": 2}'
        expected_outputs = ['[{"key":"a", "value":1}, {"key":"b", "value":2}]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_291(self, jq_binary):
        """Test: from_entries"""
        program = 'from_entries'
        input_json = '[{"key":"a", "value":1}, {"Key":"b", "Value":2}, {"name":"c", "value":3}, {"Name":"d", "Value":4}]'
        expected_outputs = ['{"a": 1, "b": 2, "c": 3, "d": 4}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_295(self, jq_binary):
        """Test: has(nan)"""
        program = 'has(nan)'
        input_json = '[0,1,2]'
        expected_outputs = ['false']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_315(self, jq_binary):
        """Test: transpose"""
        program = 'transpose'
        input_json = '[[1], [2,3]]'
        expected_outputs = ['[[1,2],[null,3]]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_316(self, jq_binary):
        """Test: transpose"""
        program = 'transpose'
        input_json = '[]'
        expected_outputs = ['[]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_318(self, jq_binary):
        """Test: bsearch(0,2,4)"""
        program = 'bsearch(0,2,4)'
        input_json = '[1,2,3]'
        expected_outputs = ['-1', '1', '-4']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_321(self, jq_binary):
        """Test: gmtime"""
        program = 'gmtime'
        input_json = '1425599507'
        expected_outputs = ['[2015,2,5,23,51,47,4,63]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_347(self, jq_binary):
        """Test: isempty(empty)"""
        program = 'isempty(empty)'
        input_json = 'null'
        expected_outputs = ['true']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_364(self, jq_binary):
        """Test: abs"""
        program = 'abs'
        input_json = '"abc"'
        expected_outputs = ['"abc"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_378(self, jq_binary):
        """Test: debug"""
        program = 'debug'
        input_json = '1'
        expected_outputs = ['1']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_393(self, jq_binary):
        """Test: walk(.)"""
        program = 'walk(.)'
        input_json = '{"x":0}'
        expected_outputs = ['{"x":0}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_other_394(self, jq_binary):
        """Test: walk(1)"""
        program = 'walk(1)'
        input_json = '{"x":0}'
        expected_outputs = ['1']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

class TestPipe:
    """Pipe tests - 41 cases."""

    def test_pipe_23(self, jq_binary):
        """Test: .foo | .bar"""
        program = '.foo | .bar'
        input_json = '{"foo": {"bar": 42}, "bar": "badvalue"}'
        expected_outputs = ['42']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_48(self, jq_binary):
        """Test: {x: (1,2)},{x:3} | .x"""
        program = '{x: (1,2)},{x:3} | .x'
        input_json = 'null'
        expected_outputs = ['1', '2', '3']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_83(self, jq_binary):
        """Test: 1 as $x | 2 as $y | [$x,$y,$x]"""
        program = '1 as $x | 2 as $y | [$x,$y,$x]'
        input_json = 'null'
        expected_outputs = ['[1,2,1]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_85(self, jq_binary):
        """Test: 42 as $x | . | . | . + 432 | $x + 1"""
        program = '42 as $x | . | . | . + 432 | $x + 1'
        input_json = '34324'
        expected_outputs = ['43']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_86(self, jq_binary):
        """Test: 1 as $x | [$x,$x,$x as $x | $x]"""
        program = '1 as $x | [$x,$x,$x as $x | $x]'
        input_json = 'null'
        expected_outputs = ['[1,1,1]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_88(self, jq_binary):
        """Test: . as {as: $kw, \"str\": $str, (\"e\"+\"x\"+\"p\"): $exp} | [$kw, $str, $exp]"""
        program = '. as {as: $kw, "str": $str, ("e"+"x"+"p"): $exp} | [$kw, $str, $exp]'
        input_json = '{"as": 1, "str": 2, "exp": 3}'
        expected_outputs = ['[1, 2, 3]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_90(self, jq_binary):
        """Test: . as $i | . as [$i] | $i"""
        program = '. as $i | . as [$i] | $i'
        input_json = '[0]'
        expected_outputs = ['0']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_91(self, jq_binary):
        """Test: . as [$i] | . as $i | $i"""
        program = '. as [$i] | . as $i | $i'
        input_json = '[0]'
        expected_outputs = ['[0]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_128(self, jq_binary):
        """Test: def f: . + 1; def g: def g: . + 100; f | g | f; (f | g), g"""
        program = 'def f: . + 1; def g: def g: . + 100; f | g | f; (f | g), g'
        input_json = '3.0'
        expected_outputs = ['106.0', '105.0']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_132(self, jq_binary):
        """Test: def a: 0; . | a"""
        program = 'def a: 0; . | a'
        input_json = 'null'
        expected_outputs = ['0']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_144(self, jq_binary):
        """Test: def f(x): x | x; f([.], . + [42])"""
        program = 'def f(x): x | x; f([.], . + [42])'
        input_json = '[1,2,3]'
        expected_outputs = ['[[[1,2,3]]]', '[[1,2,3],42]', '[[1,2,3,42]]', '[1,2,3,42,42]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_145(self, jq_binary):
        """Test: def f: .+1; def g: f; def f: .+100; def f(a):a+.+11; [(g|f(20)), f]"""
        program = 'def f: .+1; def g: f; def f: .+100; def f(a):a+.+11; [(g|f(20)), f]'
        input_json = '1'
        expected_outputs = ['[33,101]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_146(self, jq_binary):
        """Test: def id(x):x; 2000 as $x | def f(x):1 as $x | id([$x, x, x]); def g(x): 100 as $x..."""
        program = 'def id(x):x; 2000 as $x | def f(x):1 as $x | id([$x, x, x]); def g(x): 100 as $x | f($x,$x+x); g($x)'
        input_json = '"more testing"'
        expected_outputs = ['[1,100,2100.0,100,2100.0]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_154(self, jq_binary):
        """Test: . as {$a, b: [$c, {$d}]} | [$a, $c, $d]"""
        program = '. as {$a, b: [$c, {$d}]} | [$a, $c, $d]'
        input_json = '{"a":1, "b":[2,{"d":3}]}'
        expected_outputs = ['[1,2,3]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_155(self, jq_binary):
        """Test: . as {$a, $b:[$c, $d]}| [$a, $b, $c, $d]"""
        program = '. as {$a, $b:[$c, $d]}| [$a, $b, $c, $d]'
        input_json = '{"a":1, "b":[2,{"d":3}]}'
        expected_outputs = ['[1,[2,{"d":3}],2,{"d":3}]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_169(self, jq_binary):
        """Test: . as $dot|any($dot[];not)"""
        program = '. as $dot|any($dot[];not)'
        input_json = '[1,2,3,4,true,false,1,2,3,4,5]'
        expected_outputs = ['true']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_170(self, jq_binary):
        """Test: . as $dot|any($dot[];not)"""
        program = '. as $dot|any($dot[];not)'
        input_json = '[1,2,3,4,true]'
        expected_outputs = ['false']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_171(self, jq_binary):
        """Test: . as $dot|all($dot[];.)"""
        program = '. as $dot|all($dot[];.)'
        input_json = '[1,2,3,4,true,false,1,2,3,4,5]'
        expected_outputs = ['false']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_172(self, jq_binary):
        """Test: . as $dot|all($dot[];.)"""
        program = '. as $dot|all($dot[];.)'
        input_json = '[1,2,3,4,true]'
        expected_outputs = ['true']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_199(self, jq_binary):
        """Test: del(.), del(empty), del((.foo,.bar,.baz) | .[2,3,0]), del(.foo[0], .bar[0], .foo..."""
        program = 'del(.), del(empty), del((.foo,.bar,.baz) | .[2,3,0]), del(.foo[0], .bar[0], .foo, .baz.bar[0].x)'
        input_json = '{"foo": [0,1,2,3,4], "bar": [0,1]}'
        expected_outputs = ['null', '{"foo": [0,1,2,3,4], "bar": [0,1]}', '{"foo": [1,4], "bar": [1]}', '{"bar": [1]}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_208(self, jq_binary):
        """Test: .foo |= .+1"""
        program = '.foo |= .+1'
        input_json = '{"foo": 42}'
        expected_outputs = ['{"foo": 43}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_212(self, jq_binary):
        """Test: .[0].a |= {\"old\":., \"new\":(.+1)}"""
        program = '.[0].a |= {"old":., "new":(.+1)}'
        input_json = '[{"a":1,"b":2}]'
        expected_outputs = ['[{"a":{"old":1, "new":2},"b":2}]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_217(self, jq_binary):
        """Test: .foo[1,4,2,3] |= empty"""
        program = '.foo[1,4,2,3] |= empty'
        input_json = '{"foo":[0,1,2,3,4,5]}'
        expected_outputs = ['{"foo":[0,5]}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_292(self, jq_binary):
        """Test: with_entries(.key |= \"KEY_\" + .)"""
        program = 'with_entries(.key |= "KEY_" + .)'
        input_json = '{"a": 1, "b": 2}'
        expected_outputs = ['{"KEY_a": 1, "KEY_b": 2}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_345(self, jq_binary):
        """Test: (.a as $x | .b) = \"b\""""
        program = '(.a as $x | .b) = "b"'
        input_json = '{"a":null,"b":null}'
        expected_outputs = ['{"a":null,"b":"b"}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_352(self, jq_binary):
        """Test: \"-1\"|IN(builtins[] / \"/\"|.[1])"""
        program = '"-1"|IN(builtins[] / "/"|.[1])'
        input_json = 'null'
        expected_outputs = ['false']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_354(self, jq_binary):
        """Test: builtins|any(.[:1] == \"_\")"""
        program = 'builtins|any(.[:1] == "_")'
        input_json = 'null'
        expected_outputs = ['false']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_357(self, jq_binary):
        """Test: .x | tojson"""
        program = '.x | tojson'
        input_json = '{"x":13911860366432393}'
        expected_outputs = ['"13911860366432393"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_362(self, jq_binary):
        """Test: . |= try . catch ."""
        program = '. |= try . catch .'
        input_json = '1'
        expected_outputs = ['1']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_368(self, jq_binary):
        """Test: 123 as $label | $label"""
        program = '123 as $label | $label'
        input_json = 'null'
        expected_outputs = ['123']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_373(self, jq_binary):
        """Test: 1 as $x | \"2\" as $y | \"3\" as $z | { $x, as, $y: 4, ($z): 5, if: 6, foo: 7 }"""
        program = '1 as $x | "2" as $y | "3" as $z | { $x, as, $y: 4, ($z): 5, if: 6, foo: 7 }'
        input_json = '{"as":8}'
        expected_outputs = ['{"x":1,"as":8,"2":4,"3":5,"if":6,"foo":7}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_374(self, jq_binary):
        """Test: fromjson | isnan"""
        program = 'fromjson | isnan'
        input_json = '"nan"'
        expected_outputs = ['true']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_375(self, jq_binary):
        """Test: tojson | fromjson"""
        program = 'tojson | fromjson'
        input_json = '{"a":nan}'
        expected_outputs = ['{"a":null}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_376(self, jq_binary):
        """Test: fromjson | isnan"""
        program = 'fromjson | isnan'
        input_json = '"nan1234"'
        # jq treats this as invalid JSON in fromjson, so no output is expected.
        expected_outputs = []
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_379(self, jq_binary):
        """Test: \"foo\" | try ((try . catch \"caught too much\") | error) catch \"caught just right\""""
        program = '"foo" | try ((try . catch "caught too much") | error) catch "caught just right"'
        input_json = 'null'
        expected_outputs = ['"caught just right"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_384(self, jq_binary):
        """Test: try ((try error catch \"inner catch \\(.)\")|error) catch \"outer catch \\(.)\""""
        program = 'try ((try error catch "inner catch \\(.)")|error) catch "outer catch \\(.)"'
        input_json = '"foo"'
        expected_outputs = ['"outer catch inner catch foo"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_386(self, jq_binary):
        """Test: {foo: \"bar\"} | .foo |= .?"""
        program = '{foo: "bar"} | .foo |= .?'
        input_json = 'null'
        expected_outputs = ['{"foo": "bar"}']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_387(self, jq_binary):
        """Test: . |= try 2"""
        program = '. |= try 2'
        input_json = '1'
        expected_outputs = ['2']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_388(self, jq_binary):
        """Test: . |= try 2 catch 3"""
        program = '. |= try 2 catch 3'
        input_json = '1'
        expected_outputs = ['2']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_408(self, jq_binary):
        """Test: try (\"foobar\" | .[1.5:3.5] = \"xyz\") catch ."""
        program = 'try ("foobar" | .[1.5:3.5] = "xyz") catch .'
        input_json = 'null'
        expected_outputs = ['"Cannot update string slices"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_pipe_410(self, jq_binary):
        """Test: try (\"foobar\" | .[1.5]) catch ."""
        program = 'try ("foobar" | .[1.5]) catch .'
        input_json = 'null'
        expected_outputs = ['"Cannot index string with number"']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

class TestUserDefinedFunctions:
    """User Defined Functions tests - 5 cases."""

    def test_user_defined_functions_129(self, jq_binary):
        """Test: def f: (1000,2000); f"""
        program = 'def f: (1000,2000); f'
        input_json = '123412345'
        expected_outputs = ['1000', '2000']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_user_defined_functions_130(self, jq_binary):
        """Test: def f(a;b;c;d;e;f): [a+1,b,c,d,e,f]; f(.[0];.[1];.[0];.[0];.[0];.[0])"""
        program = 'def f(a;b;c;d;e;f): [a+1,b,c,d,e,f]; f(.[0];.[1];.[0];.[0];.[0];.[0])'
        input_json = '[1,2]'
        expected_outputs = ['[2,2,1,1,1,1]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_user_defined_functions_131(self, jq_binary):
        """Test: def f: 1; def g: f, def f: 2; def g: 3; f, def f: g; f, g; def f: 4; [f, def f: ..."""
        program = 'def f: 1; def g: f, def f: 2; def g: 3; f, def f: g; f, g; def f: 4; [f, def f: g; def g: 5; f, g]+[f,g]'
        input_json = 'null'
        expected_outputs = ['[4,1,2,3,3,5,4,1,2,3,3]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_user_defined_functions_133(self, jq_binary):
        """Test: def f(a;b;c;d;e;f;g;h;i;j): [j,i,h,g,f,e,d,c,b,a]; f(.[0];.[1];.[2];.[3];.[4];.[..."""
        program = 'def f(a;b;c;d;e;f;g;h;i;j): [j,i,h,g,f,e,d,c,b,a]; f(.[0];.[1];.[2];.[3];.[4];.[5];.[6];.[7];.[8];.[9])'
        input_json = '[0,1,2,3,4,5,6,7,8,9]'
        expected_outputs = ['[9,8,7,6,5,4,3,2,1,0]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"

    def test_user_defined_functions_222(self, jq_binary):
        """Test: def x: .[1,2]; x=10"""
        program = 'def x: .[1,2]; x=10'
        input_json = '[0,1,2]'
        expected_outputs = ['[0,10,10]']
        
        result = subprocess.run(
            [str(jq_binary), "-c", program],
            input=input_json,
            capture_output=True,
            text=True
        )
        
        # Parse outputs as JSON and compare semantically
        # Note: We only check output values, not exit code, to match jq internal test behavior
        actual_lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]
        actual_parsed = [json.loads(line) for line in actual_lines]
        expected_parsed = [json.loads(line.strip()) for line in expected_outputs]
        assert actual_parsed == expected_parsed, f"Expected {expected_parsed}, got {actual_parsed}"



class TestBasicFeatures:
    """Basic jq functionality tests - 17 cases."""

    def test_identity_filter(self, jq_binary, tmp_path):
        """Test identity filter '.' - returns input unchanged."""
        import json
        result = subprocess.run([str(jq_binary), '.'], input='{"name": "John", "age": 30}', capture_output=True, text=True)
        assert result.returncode == 0
        assert json.loads(result.stdout) == {"name": "John", "age": 30}

    def test_field_access(self, jq_binary):
        """Test accessing a specific field."""
        result = subprocess.run([str(jq_binary), '.name'], input='{"name": "Alice", "age": 25}', capture_output=True, text=True)
        assert result.returncode == 0
        assert result.stdout.strip() == '"Alice"'

    def test_nested_field_access(self, jq_binary):
        """Test accessing nested fields."""
        result = subprocess.run([str(jq_binary), '.person.address.city'], input='{"person": {"name": "Bob", "address": {"city": "NYC"}}}', capture_output=True, text=True)
        assert result.returncode == 0
        assert result.stdout.strip() == '"NYC"'

    def test_array_index(self, jq_binary):
        """Test accessing array elements by index."""
        result = subprocess.run([str(jq_binary), '.[1]'], input='["apple", "banana", "cherry"]', capture_output=True, text=True)
        assert result.returncode == 0
        assert result.stdout.strip() == '"banana"'

    def test_array_iteration(self, jq_binary):
        """Test iterating over array elements."""
        result = subprocess.run([str(jq_binary), '.[]'], input='[1, 2, 3]', capture_output=True, text=True)
        assert result.returncode == 0
        assert result.stdout.strip().split('\n') == ['1', '2', '3']

    def test_array_length(self, jq_binary):
        """Test getting array length."""
        result = subprocess.run([str(jq_binary), 'length'], input='[1, 2, 3, 4, 5]', capture_output=True, text=True)
        assert result.returncode == 0
        assert result.stdout.strip() == '5'

    def test_map_function(self, jq_binary):
        """Test map function to transform array elements."""
        import json
        result = subprocess.run([str(jq_binary), 'map(. * 2)'], input='[1, 2, 3]', capture_output=True, text=True)
        assert result.returncode == 0
        assert json.loads(result.stdout) == [2, 4, 6]

    def test_select_filter(self, jq_binary):
        """Test select to filter array elements."""
        result = subprocess.run([str(jq_binary), '.[] | select(. > 3)'], input='[1, 2, 3, 4, 5]', capture_output=True, text=True)
        assert result.returncode == 0
        assert result.stdout.strip().split('\n') == ['4', '5']

    def test_keys_function(self, jq_binary):
        """Test keys function to get object keys."""
        import json
        result = subprocess.run([str(jq_binary), 'keys'], input='{"z": 1, "a": 2, "m": 3}', capture_output=True, text=True)
        assert result.returncode == 0
        assert json.loads(result.stdout) == ["a", "m", "z"]

    def test_type_function(self, jq_binary):
        """Test type function to get value type."""
        for input_json, expected_type in [('123', 'number'), ('"hello"', 'string'), ('true', 'boolean'), ('null', 'null'), ('[1,2]', 'array'), ('{"a":1}', 'object')]:
            result = subprocess.run([str(jq_binary), 'type'], input=input_json, capture_output=True, text=True)
            assert result.returncode == 0
            assert result.stdout.strip() == f'"{expected_type}"'

    def test_pipe_operator(self, jq_binary):
        """Test pipe operator to chain filters."""
        import json
        result = subprocess.run([str(jq_binary), '.users | map(.name)'], input='{"users": [{"name": "Alice", "age": 30}, {"name": "Bob", "age": 25}]}', capture_output=True, text=True)
        assert result.returncode == 0
        assert json.loads(result.stdout) == ["Alice", "Bob"]

    def test_comma_operator(self, jq_binary):
        """Test comma operator to produce multiple outputs."""
        result = subprocess.run([str(jq_binary), '.a, .b'], input='{"a": 1, "b": 2}', capture_output=True, text=True)
        assert result.returncode == 0
        assert result.stdout.strip().split('\n') == ['1', '2']

    def test_file_input(self, jq_binary, tmp_path):
        """Test reading JSON from a file."""
        json_file = tmp_path / "test.json"
        json_file.write_text('{"message": "hello from file"}')
        result = subprocess.run([str(jq_binary), '.message', str(json_file)], capture_output=True, text=True)
        assert result.returncode == 0
        assert result.stdout.strip() == '"hello from file"'

    def test_invalid_json(self, jq_binary):
        """Test that invalid JSON produces an error."""
        result = subprocess.run([str(jq_binary), '.'], input='{invalid json}', capture_output=True, text=True)
        assert result.returncode != 0

    def test_compact_output(self, jq_binary):
        """Test compact output format with -c flag."""
        result = subprocess.run([str(jq_binary), '-c', '.'], input='{"a": 1, "b": 2}', capture_output=True, text=True)
        assert result.returncode == 0
        assert result.stdout.strip() in ['{"a":1,"b":2}', '{"b":2,"a":1}']

    def test_has_function(self, jq_binary):
        """Test has() function to check for key existence."""
        result = subprocess.run([str(jq_binary), 'has("name")'], input='{"name": "Alice", "age": 30}', capture_output=True, text=True)
        assert result.returncode == 0
        assert result.stdout.strip() == 'true'

    def test_add_function(self, jq_binary):
        """Test add function to sum array elements."""
        result = subprocess.run([str(jq_binary), 'add'], input='[1, 2, 3, 4, 5]', capture_output=True, text=True)
        assert result.returncode == 0
        assert result.stdout.strip() == '15'
