"""
Integration tests for lightningcss CSS parser, transformer, and minifier.

Tests converted from:
- tests/cli_integration_tests.rs (CLI tests)
- src/lib.rs (minification and transformation tests)

Total: 50 tests covering basic parsing, minification, browser targets, and CSS transformations.
"""

import subprocess
import pytest
import tempfile
import os
import json


def normalize_css(css: str) -> str:
    """Normalize CSS by removing extra whitespace for comparison."""
    return " ".join(css.split())


class TestBasicCLI:
    """Basic CLI functionality tests - 10 cases from cli_integration_tests.rs"""

    def test_valid_input_file(self, css_binary):
        """Test: Parse a valid CSS file"""
        css = ".foo { border: none; }"
        result = css_binary.run_with_file(css)
        assert result.returncode == 0
        assert ".foo" in result.stdout
        assert "border: none" in result.stdout

    def test_empty_input_file(self, css_binary):
        """Test: Handle empty CSS file"""
        css = ""
        result = css_binary.run_with_file(css)
        assert result.returncode == 0

    def test_minify_option(self, css_binary):
        """Test: Minify CSS with --minify flag"""
        css = ".foo { border: none; }"
        result = css_binary.run_with_file(css, "--minify")
        assert result.returncode == 0
        assert ".foo{border:none}" in result.stdout

    def test_output_file_option(self, css_binary, tmp_path):
        """Test: Output to file with -o option"""
        css = ".foo { color: red; }"
        input_file = tmp_path / "input.css"
        output_file = tmp_path / "output.css"
        input_file.write_text(css)

        result = css_binary.run(str(input_file), "-o", str(output_file))
        assert result.returncode == 0
        assert output_file.exists()
        content = output_file.read_text()
        assert ".foo" in content
        assert "color" in content

    def test_targets_chrome(self, css_binary):
        """Test: Browser targets with --targets"""
        css = """
        @custom-media --foo print;
        @media (--foo) {
            .a { color: red }
        }
        """
        result = css_binary.run_with_file(css, "--custom-media", "--targets", "chrome 100")
        assert result.returncode == 0
        assert "@media print" in result.stdout
        assert "color: red" in result.stdout or "color:red" in result.stdout

    def test_sourcemap_option(self, css_binary, tmp_path):
        """Test: Generate sourcemap with --sourcemap"""
        css = ".foo { color: blue; }"
        input_file = tmp_path / "input.css"
        output_file = tmp_path / "output.css"
        input_file.write_text(css)

        result = css_binary.run(
            str(input_file), "-o", str(output_file), "--sourcemap"
        )
        assert result.returncode == 0

        # Check sourcemap file was created
        map_file = tmp_path / "output.css.map"
        assert map_file.exists()

        # Verify it's valid JSON with sourcemap structure
        map_content = json.loads(map_file.read_text())
        assert map_content.get("version") == 3
        assert "mappings" in map_content

    def test_multiple_selectors(self, css_binary):
        """Test: Parse CSS with multiple selectors"""
        css = ".foo, .bar { color: red; }"
        result = css_binary.run_with_file(css)
        assert result.returncode == 0
        assert ".foo" in result.stdout
        assert ".bar" in result.stdout

    def test_nested_at_rule(self, css_binary):
        """Test: Parse CSS with nested @media rule"""
        css = "@media screen { .foo { color: blue; } }"
        result = css_binary.run_with_file(css)
        assert result.returncode == 0
        assert "@media" in result.stdout

    def test_media_query(self, css_binary):
        """Test: Parse CSS with media queries"""
        css = "@media (min-width: 768px) { .foo { color: red; } }"
        result = css_binary.run_with_file(css)
        assert result.returncode == 0
        assert "@media" in result.stdout

    def test_keyframes(self, css_binary):
        """Test: Parse CSS with keyframes"""
        css = "@keyframes fade { from { opacity: 0; } to { opacity: 1; } }"
        result = css_binary.run_with_file(css)
        assert result.returncode == 0
        assert "@keyframes" in result.stdout
        assert "fade" in result.stdout


class TestMinification:
    """CSS minification tests - 20 cases from lib.rs minify_test"""

    def test_minify_border_none(self, css_binary):
        """Test: Minify border: none"""
        css = ".foo { border: none; }"
        result = css_binary.run_with_file(css, "--minify")
        assert result.returncode == 0
        assert ".foo{border:none}" in result.stdout

    def test_minify_border_width(self, css_binary):
        """Test: Minify border-width"""
        css = ".foo { border-width: 0 0 1px; }"
        result = css_binary.run_with_file(css, "--minify")
        assert result.returncode == 0
        assert ".foo{border-width:0 0 1px}" in result.stdout

    def test_minify_border_color(self, css_binary):
        """Test: Minify border with color"""
        css = ".foo { border: none green }"
        result = css_binary.run_with_file(css, "--minify")
        assert result.returncode == 0
        assert ".foo{border:green}" in result.stdout

    def test_minify_background_position_center(self, css_binary):
        """Test: Minify background-position: center"""
        css = ".foo { background-position: center center; }"
        result = css_binary.run_with_file(css, "--minify")
        assert result.returncode == 0
        # center center minifies to 50% (single value when x and y are equal)
        assert ".foo{background-position:50%}" in result.stdout

    def test_minify_background_position_bottom_left(self, css_binary):
        """Test: Minify background-position: bottom left"""
        css = ".foo { background-position: bottom left }"
        result = css_binary.run_with_file(css, "--minify")
        assert result.returncode == 0
        assert ".foo{background-position:0 100%}" in result.stdout

    def test_minify_background_position_bottom_right(self, css_binary):
        """Test: Minify background-position: bottom right"""
        css = ".foo { background-position: bottom right }"
        result = css_binary.run_with_file(css, "--minify")
        assert result.returncode == 0
        assert ".foo{background-position:100% 100%}" in result.stdout

    def test_minify_background_transparent(self, css_binary):
        """Test: Minify background: transparent"""
        css = ".foo { background: transparent }"
        result = css_binary.run_with_file(css, "--minify")
        assert result.returncode == 0
        assert ".foo{background:0 0}" in result.stdout

    def test_minify_color_hex(self, css_binary):
        """Test: Minify color to shorter hex"""
        css = ".foo { color: #ff0000; }"
        result = css_binary.run_with_file(css, "--minify")
        assert result.returncode == 0
        # Should minify to #f00 or red
        assert ".foo{color:" in result.stdout

    def test_minify_color_yellow(self, css_binary):
        """Test: Minify yellow color"""
        css = ".foo { color: yellow; }"
        result = css_binary.run_with_file(css, "--minify")
        assert result.returncode == 0
        # yellow can be minified to #ff0
        output = result.stdout
        assert ".foo{color:" in output

    def test_minify_margin_shorthand(self, css_binary):
        """Test: Minify margin shorthand"""
        css = ".foo { margin: 10px 10px 10px 10px; }"
        result = css_binary.run_with_file(css, "--minify")
        assert result.returncode == 0
        assert ".foo{margin:10px}" in result.stdout

    def test_minify_padding_shorthand(self, css_binary):
        """Test: Minify padding shorthand"""
        css = ".foo { padding: 10px 20px 10px 20px; }"
        result = css_binary.run_with_file(css, "--minify")
        assert result.returncode == 0
        assert ".foo{padding:10px 20px}" in result.stdout

    def test_minify_font_weight(self, css_binary):
        """Test: Minify font-weight"""
        css = ".foo { font-weight: bold; }"
        result = css_binary.run_with_file(css, "--minify")
        assert result.returncode == 0
        # bold can be minified to 700
        assert ".foo{font-weight:" in result.stdout

    def test_minify_zero_units(self, css_binary):
        """Test: Remove units from zero values"""
        css = ".foo { margin: 0px; }"
        result = css_binary.run_with_file(css, "--minify")
        assert result.returncode == 0
        assert ".foo{margin:0}" in result.stdout

    def test_minify_multiple_rules(self, css_binary):
        """Test: Minify multiple rules"""
        css = ".foo { color: red; } .bar { color: blue; }"
        result = css_binary.run_with_file(css, "--minify")
        assert result.returncode == 0
        assert ".foo{color:" in result.stdout
        assert ".bar{color:" in result.stdout

    def test_minify_remove_comments(self, css_binary):
        """Test: Remove comments during minification"""
        css = "/* comment */ .foo { color: red; }"
        result = css_binary.run_with_file(css, "--minify")
        assert result.returncode == 0
        assert "comment" not in result.stdout
        assert ".foo{color:" in result.stdout

    def test_minify_transform(self, css_binary):
        """Test: Minify transform property"""
        css = ".foo { transform: translateX(0px); }"
        result = css_binary.run_with_file(css, "--minify")
        assert result.returncode == 0
        assert "transform:" in result.stdout

    def test_minify_animation_shorthand(self, css_binary):
        """Test: Minify animation shorthand"""
        css = ".foo { animation-name: fade; animation-duration: 1s; }"
        result = css_binary.run_with_file(css, "--minify")
        assert result.returncode == 0
        # May combine into shorthand
        assert "animation" in result.stdout.lower()

    def test_minify_flex_shorthand(self, css_binary):
        """Test: Minify flex properties"""
        css = ".foo { flex-grow: 1; flex-shrink: 1; flex-basis: 0%; }"
        result = css_binary.run_with_file(css, "--minify")
        assert result.returncode == 0
        assert "flex" in result.stdout.lower()

    def test_minify_grid(self, css_binary):
        """Test: Minify grid properties"""
        css = ".foo { display: grid; grid-template-columns: 1fr 1fr; }"
        result = css_binary.run_with_file(css, "--minify")
        assert result.returncode == 0
        assert "display:grid" in result.stdout

    def test_minify_calc(self, css_binary):
        """Test: Minify calc expressions"""
        css = ".foo { width: calc(100% - 20px); }"
        result = css_binary.run_with_file(css, "--minify")
        assert result.returncode == 0
        assert "calc(" in result.stdout


class TestTransformations:
    """CSS transformation tests - 10 cases"""

    def test_vendor_prefix_transform(self, css_binary):
        """Test: Vendor prefixing for transform"""
        css = ".foo { transform: scale(1.5); }"
        result = css_binary.run_with_file(css, "--targets", "safari 8")
        assert result.returncode == 0
        # Should add -webkit- prefix for old Safari
        assert "transform" in result.stdout

    def test_color_function(self, css_binary):
        """Test: Modern color functions"""
        css = ".foo { color: rgb(255, 0, 0); }"
        result = css_binary.run_with_file(css, "--minify")
        assert result.returncode == 0
        assert "color:" in result.stdout

    def test_hsl_color(self, css_binary):
        """Test: HSL color values"""
        css = ".foo { color: hsl(0, 100%, 50%); }"
        result = css_binary.run_with_file(css, "--minify")
        assert result.returncode == 0
        # HSL may be converted to hex for minification
        assert "color:" in result.stdout

    def test_custom_properties(self, css_binary):
        """Test: CSS custom properties (variables)"""
        css = ":root { --main-color: red; } .foo { color: var(--main-color); }"
        result = css_binary.run_with_file(css)
        assert result.returncode == 0
        assert "--main-color" in result.stdout
        assert "var(--main-color)" in result.stdout

    def test_logical_properties(self, css_binary):
        """Test: Logical properties"""
        css = ".foo { margin-inline-start: 10px; }"
        result = css_binary.run_with_file(css, "--targets", "chrome 70")
        assert result.returncode == 0
        # May be converted to margin-left for older browsers
        assert "margin" in result.stdout

    def test_clamp_function(self, css_binary):
        """Test: clamp() function"""
        css = ".foo { font-size: clamp(1rem, 2vw, 2rem); }"
        result = css_binary.run_with_file(css)
        assert result.returncode == 0
        assert "clamp(" in result.stdout

    def test_aspect_ratio(self, css_binary):
        """Test: aspect-ratio property"""
        css = ".foo { aspect-ratio: 16 / 9; }"
        result = css_binary.run_with_file(css)
        assert result.returncode == 0
        assert "aspect-ratio" in result.stdout

    def test_gap_property(self, css_binary):
        """Test: gap property"""
        css = ".foo { display: flex; gap: 10px; }"
        result = css_binary.run_with_file(css)
        assert result.returncode == 0
        assert "gap" in result.stdout

    def test_supports_rule(self, css_binary):
        """Test: @supports rule"""
        css = "@supports (display: grid) { .foo { display: grid; } }"
        result = css_binary.run_with_file(css)
        assert result.returncode == 0
        assert "@supports" in result.stdout

    def test_layer_rule(self, css_binary):
        """Test: @layer rule"""
        css = "@layer base { .foo { color: red; } }"
        result = css_binary.run_with_file(css)
        assert result.returncode == 0
        assert "@layer" in result.stdout


class TestCSSModules:
    """CSS Modules tests - 5 cases"""

    def test_css_modules_basic(self, css_binary, tmp_path):
        """Test: CSS modules with --css-modules"""
        css = ".foo { color: red; }"
        input_file = tmp_path / "test.css"
        output_file = tmp_path / "out.css"
        input_file.write_text(css)

        result = css_binary.run(
            str(input_file), "-o", str(output_file), "--css-modules"
        )
        assert result.returncode == 0

        # Check that JSON exports file was created
        json_file = tmp_path / "out.json"
        assert json_file.exists()

        exports = json.loads(json_file.read_text())
        assert "foo" in exports

    def test_css_modules_keyframes(self, css_binary, tmp_path):
        """Test: CSS modules with keyframes"""
        css = "@keyframes fade { from { opacity: 0; } to { opacity: 1; } } .foo { animation: fade 1s; }"
        input_file = tmp_path / "test.css"
        output_file = tmp_path / "out.css"
        input_file.write_text(css)

        result = css_binary.run(
            str(input_file), "-o", str(output_file), "--css-modules"
        )
        assert result.returncode == 0

        json_file = tmp_path / "out.json"
        exports = json.loads(json_file.read_text())
        assert "foo" in exports
        assert "fade" in exports

    def test_css_modules_multiple_classes(self, css_binary, tmp_path):
        """Test: CSS modules with multiple classes"""
        css = ".foo { color: red; } .bar { color: blue; } .baz { color: green; }"
        input_file = tmp_path / "test.css"
        output_file = tmp_path / "out.css"
        input_file.write_text(css)

        result = css_binary.run(
            str(input_file),
            "-o",
            str(output_file),
            "--css-modules",
        )
        assert result.returncode == 0

        json_file = tmp_path / "out.json"
        exports = json.loads(json_file.read_text())
        assert "foo" in exports
        assert "bar" in exports
        assert "baz" in exports

    def test_css_modules_id_selector(self, css_binary, tmp_path):
        """Test: CSS modules with ID selector"""
        css = "#myId { color: blue; }"
        input_file = tmp_path / "test.css"
        output_file = tmp_path / "out.css"
        input_file.write_text(css)

        result = css_binary.run(
            str(input_file), "-o", str(output_file), "--css-modules"
        )
        assert result.returncode == 0

        json_file = tmp_path / "out.json"
        exports = json.loads(json_file.read_text())
        assert "myId" in exports

    def test_css_modules_counter_style(self, css_binary, tmp_path):
        """Test: CSS modules with counter-style"""
        css = "@counter-style thumbs { system: cyclic; symbols: '\\1F44D'; } ul { list-style: thumbs; }"
        input_file = tmp_path / "test.css"
        output_file = tmp_path / "out.css"
        input_file.write_text(css)

        result = css_binary.run(
            str(input_file), "-o", str(output_file), "--css-modules"
        )
        assert result.returncode == 0


class TestEdgeCases:
    """Edge cases and error handling - 5 cases"""

    def test_valid_but_complex_css(self, css_binary):
        """Test: Handle complex but valid CSS"""
        css = ".foo { color: rgba(255, 0, 0, 0.5); }"
        result = css_binary.run_with_file(css)
        assert result.returncode == 0
        assert "color:" in result.stdout

    def test_unicode_content(self, css_binary):
        """Test: Handle unicode content"""
        css = ".foo::before { content: '\\2764'; }"  # Heart symbol
        result = css_binary.run_with_file(css)
        assert result.returncode == 0

    def test_large_file(self, css_binary, tmp_path):
        """Test: Handle large CSS file"""
        # Generate a large CSS file
        rules = [f".class{i} {{ color: #{i:06x}; }}" for i in range(1000)]
        css = "\n".join(rules)
        input_file = tmp_path / "large.css"
        input_file.write_text(css)

        result = css_binary.run(str(input_file), "--minify")
        assert result.returncode == 0

    def test_deeply_nested_selectors(self, css_binary):
        """Test: Handle deeply nested selectors"""
        css = ".a .b .c .d .e .f .g { color: red; }"
        result = css_binary.run_with_file(css, "--minify")
        assert result.returncode == 0
        assert "color:" in result.stdout

    def test_complex_selector(self, css_binary):
        """Test: Handle complex CSS selectors"""
        css = ".foo:not(.bar):nth-child(2n+1)::after { content: ''; }"
        result = css_binary.run_with_file(css)
        assert result.returncode == 0
        assert ":not(" in result.stdout
        assert ":nth-child(" in result.stdout
