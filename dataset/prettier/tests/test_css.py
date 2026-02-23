"""
Integration tests for Prettier css formatting.

Auto-generated from Prettier snapshot tests.
Total: 50 tests
"""

import subprocess
import pytest


class TestAtrule:
    """Tests for atrule formatting."""

    def test_0000_at_root_css(self, prettier_binary):
        """Test: at-root.css"""
        input_code = ".parent {\n    @at-root {\n        .child1 {\n            width: 100px;\n        }\n        .child2 {\n            width: 200px;\n        }\n    }\n}\n.parent {\n@at-root {\n.child1 {\nwidth: 100px;\n}\n.child2 {\nwidth: 200px;\n}\n}\n}\n.parent {\n    @at-root  {\n        .child1 {\n            width: 100px;\n        }\n        .child2 {\n            width: 200px;\n        }\n    }\n}\n.parent  {\n    @at-root  {\n        .child1  {\n            width: 100px;\n        }\n        .child2  {\n            width: 200px;\n        }\n    }\n}\n.parent\n{\n@at-root\n{\n.child1\n{\nwidth\n:\n100px\n;\n}\n.child2\n{\nwidth\n:\n200px\n;\n}\n}\n}\n.parent\n\n{\n\n@at-root\n\n{\n\n.child1\n\n{\n\nwidth\n\n:\n\n100px\n\n;\n\n}\n.child2\n\n{\n\nwidth\n\n:\n\n200px\n\n;\n\n}\n\n}\n\n}\n.parent {\n    @at-root .child {\n        width: 100px;\n    }\n}\n.parent {\n@at-root .child {\nwidth: 100px;\n}\n}\n.parent{\n    @at-root .child{\n        width: 100px;\n    }\n}\n.parent  {\n    @at-root  .child  {\n        width: 100px;\n    }\n}\n.parent\n{\n@at-root\n.child\n{\nwidth\n:\n100px\n;\n}\n}\n.parent\n\n{\n\n@at-root\n\n.child\n\n{\n\nwidth\n\n:\n\n100px\n\n;\n\n}\n\n}\n.parent {\n@at-root\ninput[\ntype\n=\n'radio'\n]\n{\ncolor\n:\nred\n;\n}\n}\n@media print {\n    .page {\n        width: 8in;\n\n        @at-root (with: media) {\n            color: red;\n        }\n    }\n}\n@media print {\n.page {\nwidth: 8in;\n\n@at-root (with: media) {\ncolor: red;\n}\n}\n}\n@media print{\n    .page{\n        width: 8in;\n\n        @at-root (with:media){\n            color: red;\n        }\n    }\n}\n@media print {\n    .page {\n        width: 8in;\n\n        @at-root ( with : media ) {\n            color: red;\n        }\n    }\n}\n@media print  {\n    .page  {\n        width: 8in;\n\n        @at-root  (  with  :  media  ) {\n            color: red;\n        }\n    }\n}\n@media print  {\n    .page  {\n        width: 8in;\n\n    @at-root\n        (with: media) {\n            color: red;\n        }\n    }\n}\n@media print\n{\n.page\n{\nwidth\n:\n8in\n;\n@at-root\n(\nwith\n:\nmedia\n)\n{\ncolor\n:\nred\n;\n}\n}\n}\n@media print\n\n{\n\n.page\n\n{\n\nwidth\n\n:\n\n8in\n\n;\n\n@at-root\n\n(\n\nwith\n\n:\n\nmedia\n\n)\n\n{\n\ncolor\n:\n\nred\n\n;\n\n}\n\n}\n\n}\n@media print {\n    .page {\n        width: 8in;\n\n        @at-root (without: media) {\n            color: red;\n        }\n    }\n}\n"
        expected = '.parent {\n  @at-root {\n    .child1 {\n      width: 100px;\n    }\n    .child2 {\n      width: 200px;\n    }\n  }\n}\n.parent {\n  @at-root {\n    .child1 {\n      width: 100px;\n    }\n    .child2 {\n      width: 200px;\n    }\n  }\n}\n.parent {\n  @at-root {\n    .child1 {\n      width: 100px;\n    }\n    .child2 {\n      width: 200px;\n    }\n  }\n}\n.parent {\n  @at-root {\n    .child1 {\n      width: 100px;\n    }\n    .child2 {\n      width: 200px;\n    }\n  }\n}\n.parent {\n  @at-root {\n    .child1 {\n      width: 100px;\n    }\n    .child2 {\n      width: 200px;\n    }\n  }\n}\n.parent {\n  @at-root {\n    .child1 {\n      width: 100px;\n    }\n    .child2 {\n      width: 200px;\n    }\n  }\n}\n.parent {\n  @at-root .child {\n    width: 100px;\n  }\n}\n.parent {\n  @at-root .child {\n    width: 100px;\n  }\n}\n.parent {\n  @at-root .child {\n    width: 100px;\n  }\n}\n.parent {\n  @at-root .child {\n    width: 100px;\n  }\n}\n.parent {\n  @at-root .child {\n    width: 100px;\n  }\n}\n.parent {\n  @at-root .child {\n    width: 100px;\n  }\n}\n.parent {\n  @at-root input[type="radio"] {\n    color: red;\n  }\n}\n@media print {\n  .page {\n    width: 8in;\n\n    @at-root (with: media) {\n      color: red;\n    }\n  }\n}\n@media print {\n  .page {\n    width: 8in;\n\n    @at-root (with: media) {\n      color: red;\n    }\n  }\n}\n@media print {\n  .page {\n    width: 8in;\n\n    @at-root (with: media) {\n      color: red;\n    }\n  }\n}\n@media print {\n  .page {\n    width: 8in;\n\n    @at-root (with: media) {\n      color: red;\n    }\n  }\n}\n@media print {\n  .page {\n    width: 8in;\n\n    @at-root (with: media) {\n      color: red;\n    }\n  }\n}\n@media print {\n  .page {\n    width: 8in;\n\n    @at-root (with: media) {\n      color: red;\n    }\n  }\n}\n@media print {\n  .page {\n    width: 8in;\n    @at-root (with: media) {\n      color: red;\n    }\n  }\n}\n@media print {\n  .page {\n    width: 8in;\n\n    @at-root (with: media) {\n      color: red;\n    }\n  }\n}\n@media print {\n  .page {\n    width: 8in;\n\n    @at-root (without: media) {\n      color: red;\n    }\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="at-root.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestAttribute:
    """Tests for attribute formatting."""

    def test_0000_custom_selector_css(self, prettier_binary):
        """Test: custom-selector.css"""
        input_code = "@custom-selector :--icon i[class^='icon-'], i[class*=' icon-'];\n@custom-selector :--icon i[ class ^= 'icon-' ], i[ class *= ' icon-' ];\n@custom-selector\n:--icon\ni[\nclass\n^=\n'icon-'\n]\n,\ni[\nclass\n*=\n' icon-'\n]\n;\n"
        expected = '@custom-selector :--icon i[class^="icon-"], i[class*=" icon-"];\n@custom-selector :--icon i[class^="icon-"], i[class*=" icon-"];\n@custom-selector :--icon i[class^="icon-"], i[class*=" icon-"];\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="custom-selector.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_insensitive_css(self, prettier_binary):
        """Test: insensitive.css"""
        input_code = 'input[type="radio" i] {}\nimg[alt~="person" i][src*="lorem" i] {}\nsection:has(:not([type="radio" i], [type="checkbox" i])) {}\n\ninput[type="radio" I] {}\nimg[alt~="person" I][src*="lorem" I] {}\nsection:has(:not([type="radio" I], [type="checkbox" I])) {}\n\n[type=a   I] {}\n[type="a"   I] {}\n'
        expected = 'input[type="radio" i] {\n}\nimg[alt~="person" i][src*="lorem" i] {\n}\nsection:has(:not([type="radio" i], [type="checkbox" i])) {\n}\n\ninput[type="radio" I] {\n}\nimg[alt~="person" I][src*="lorem" I] {\n}\nsection:has(:not([type="radio" I], [type="checkbox" I])) {\n}\n\n[type="a" I] {\n}\n[type="a" I] {\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="insensitive.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_namespaces_css(self, prettier_binary):
        """Test: namespaces.css"""
        input_code = '@namespace foo "http://www.example.com";\n[foo|att=val] {}\n[*|att] {}\n[|att] {}\n[att] {}\n'
        expected = '@namespace foo "http://www.example.com";\n[foo|att="val"] {\n}\n[*|att] {\n}\n[|att] {\n}\n[att] {\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="namespaces.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_quotes_css(self, prettier_binary):
        """Test: quotes.css"""
        input_code = 'a[id=test] {}\na[id="test"] {}\na[id=\'test\'] {}\na[id=func("foo")] {}\na[class="(╯°□°）╯︵ ┻━┻"]{}\na[href^="//"] {}\na[href$="/*"] {}\na[href="http://example.com"] {}\ninput:not([type="radio"]):not([type="checkbox"]) {}\ninput:not([type="radio"], [type="checkbox"]) {}\nsection:has(:not([type="radio"], [type="checkbox"])) {}\n'
        expected = 'a[id="test"] {\n}\na[id="test"] {\n}\na[id="test"] {\n}\na[id=func("foo")] {\n}\na[class="(╯°□°）╯︵ ┻━┻"] {\n}\na[href^="//"] {\n}\na[href$="/*"] {\n}\na[href="http://example.com"] {\n}\ninput:not([type="radio"]):not([type="checkbox"]) {\n}\ninput:not([type="radio"], [type="checkbox"]) {\n}\nsection:has(:not([type="radio"], [type="checkbox"])) {\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="quotes.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0004_sensitive_css(self, prettier_binary):
        """Test: sensitive.css"""
        input_code = '[type=a s],\n[type=as],\n[type="a" s] ,\n[type="a s"],\n[type=a   s],\n[type="a"   s]{}\n\n[type=a   S] {}\n[type="a"   S] {}\n\n[type=a   x] {}\n[type=\'a\'   x] {}\n'
        expected = '[type="a" s],\n[type="as"],\n[type="a" s],\n[type="a s"],\n[type="a" s],\n[type="a" s] {\n}\n\n[type="a" S] {\n}\n[type="a" S] {\n}\n\n[type="a" x] {\n}\n[type="a" x] {\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="sensitive.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0005_spaces_css(self, prettier_binary):
        """Test: spaces.css"""
        input_code = "[lang] {}\n[ lang] {}\n[lang ] {}\n[ lang ] {}\n[  lang  ] {}\n[\nlang\n] {}\nspan[lang] {}\nspan[ lang] {}\nspan[lang ] {}\nspan[ lang ] {}\nspan[  lang  ] {}\nspan[lang='pt'] {}\nspan[lang ='pt'] {}\nspan[lang= 'pt'] {}\nspan[lang = 'pt'] {}\nspan[lang  =  'pt'] {}\nspan[lang='pt' ] {}\nspan[lang='pt'  ] {}\nspan[\nlang\n=\n'pt'\n] {}\nspan[ lang ~= 'en-us' ] {}\nspan[  lang  ~=  'en-us'  ] {}\nspan[ lang |='zh' ] {}\nspan[\nlang\n~=\n'en-us'\n] {}\na[ href ^= '#' ] {}\na[ href $= '.cn' ] {}\na[ href *= 'example' ] {}\na[\nhref\n*=\n'example'\n] {}\ninput[ type = 'radio' i ] {}\ninput[  type  =  'radio'  i  ] {}\ninput[ type ~= 'radio' i ] {}\ninput[  type  ~=  'radio'  i  ] {}\ninput[\ntype\n~=\n'radio'\ni\n] {}\nimg[ alt = 'person' ][ src = 'lorem' ] {}\nimg[ alt  =  'person' ][ src  =  'lorem' ] {}\nimg[ alt ~= 'person' ][ src *= 'lorem' ] {}\nimg[  alt  ~=  'person'  ][  src  *=  'lorem'  ] {}\nimg[\nalt\n~=\n'person'\n][\nsrc\n*=\n'lorem'\n] {}\nsection:has(:not([type='radio'], [type='checkbox'])) {}\nsection:has(:not([type='radio' i], [type='checkbox' i])) {}\nsection:has(:not([ type = 'radio' ], [ type = 'checkbox' ])) {}\nsection:has(:not([ type = 'radio' i ], [ type = 'checkbox' i ])) {}\nsection:has(:not([  type  =  'radio'  ], [  type  =  'checkbox'  ])) {}\nsection:has(:not([  type  =  'radio'  i  ], [  type  =  'checkbox'  i  ])) {}\nsection:has(:not([\ntype\n=\n'radio'\n], [\ntype\n=\n'checkbox'\n])) {}\nsection:has(:not([\ntype\n=\n'radio'\ni\n], [\ntype\n=\n'checkbox'\ni\n])) {}\n[foo|att=val] {}\n[ foo | att = val ] {}\n[  foo  |  att  =  val  ] {}\n[\nfoo\n|\natt\n=\nval\n] {}\n[*|att] {}\n[ * | att ] {}\n[  *  |  att  ] {}\n[\n*\n|\natt\n] {}\n[|att] {}\n[ | att ] {}\n[  |  att  ] {}\n[\n|\natt\n] {}\n"
        expected = '[lang] {\n}\n[lang] {\n}\n[lang] {\n}\n[lang] {\n}\n[lang] {\n}\n[lang] {\n}\nspan[lang] {\n}\nspan[lang] {\n}\nspan[lang] {\n}\nspan[lang] {\n}\nspan[lang] {\n}\nspan[lang="pt"] {\n}\nspan[lang="pt"] {\n}\nspan[lang="pt"] {\n}\nspan[lang="pt"] {\n}\nspan[lang="pt"] {\n}\nspan[lang="pt"] {\n}\nspan[lang="pt"] {\n}\nspan[lang="pt"] {\n}\nspan[lang~="en-us"] {\n}\nspan[lang~="en-us"] {\n}\nspan[lang|="zh"] {\n}\nspan[lang~="en-us"] {\n}\na[href^="#"] {\n}\na[href$=".cn"] {\n}\na[href*="example"] {\n}\na[href*="example"] {\n}\ninput[type="radio" i] {\n}\ninput[type="radio" i] {\n}\ninput[type~="radio" i] {\n}\ninput[type~="radio" i] {\n}\ninput[type~="radio" i] {\n}\nimg[alt="person"][src="lorem"] {\n}\nimg[alt="person"][src="lorem"] {\n}\nimg[alt~="person"][src*="lorem"] {\n}\nimg[alt~="person"][src*="lorem"] {\n}\nimg[alt~="person"][src*="lorem"] {\n}\nsection:has(:not([type="radio"], [type="checkbox"])) {\n}\nsection:has(:not([type="radio" i], [type="checkbox" i])) {\n}\nsection:has(:not([type="radio"], [type="checkbox"])) {\n}\nsection:has(:not([type="radio" i], [type="checkbox" i])) {\n}\nsection:has(:not([type="radio"], [type="checkbox"])) {\n}\nsection:has(:not([type="radio" i], [type="checkbox" i])) {\n}\nsection:has(:not([type="radio"], [type="checkbox"])) {\n}\nsection:has(:not([type="radio" i], [type="checkbox" i])) {\n}\n[foo|att="val"] {\n}\n[foo|att="val"] {\n}\n[foo|att="val"] {\n}\n[foo|att="val"] {\n}\n[*|att] {\n}\n[*|att] {\n}\n[*|att] {\n}\n[*|att] {\n}\n[|att] {\n}\n[|att] {\n}\n[|att] {\n}\n[|att] {\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="spaces.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestBom:
    """Tests for bom formatting."""

    def test_0000_bom_css(self, prettier_binary):
        """Test: bom.css"""
        input_code = '\ufeff\n\n/* Block comment */\n\nhtml {\n  content: "#{1}";\n\n}\n'
        expected = '\ufeff/* Block comment */\n\nhtml {\n  content: "#{1}";\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="bom.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestCase:
    """Tests for case formatting."""

    def test_0000_custom_selectors_css(self, prettier_binary):
        """Test: custom-selectors.css"""
        input_code = '@custom-selector :--camelCase .my-css-selector;\n\n:--camelCase {\n  content: red;\n}\n'
        expected = '@custom-selector :--camelCase .my-css-selector;\n\n:--camelCase {\n  content: red;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="custom-selectors.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestCharacter_Escaping:
    """Tests for character-escaping formatting."""

    def test_0000_character_escaping_css(self, prettier_binary):
        """Test: character_escaping.css"""
        input_code = '#♥ {}\n#© {}\n#“‘’” {}\n#☺☃ {}\n#⌘⌥ {}\n#𝄞♪♩♫♬ {}\n#💩 {}\n#\\? {}\n#\\@ {}\n#\\. {}\n#\\3A \\) {}\n#\\3A \\`\\( {}\n#\\31 23 {}\n#\\31 a2b3c {}\n#\\<p\\> {}\n#\\<\\>\\<\\<\\<\\>\\>\\<\\> {}\n#\\+\\+\\+\\+\\+\\+\\+\\+\\+\\+\\[\\>\\+\\+\\+\\+\\+\\+\\+\\>\\+\\+\\+\\+\\+\\+\\+\\+\\+\\+\\>\\+\\+\\+\\>\\+\\<\\<\\<\\<\\-\\]\\>\\+\\+\\.\\>\\+\\.\\+\\+\\+\\+\\+\\+\\+\\.\\.\\+\\+\\+\\.\\>\\+\\+\\.\\<\\<\\+\\+\\+\\+\\+\\+\\+\\+\\+\\+\\+\\+\\+\\+\\+\\.\\>\\.\\+\\+\\+\\.\\-\\-\\-\\-\\-\\-\\.\\-\\-\\-\\-\\-\\-\\-\\-\\.\\>\\+\\.\\>\\. {}\n#\\# {}\n#\\#\\# {}\n#\\#\\.\\#\\.\\# {}\n#\\#fake-id {} /* matches the element with id="#fake-id" */\n#\\_ {}\n#\\{\\} {}\n#\\.fake\\-class {}\n#foo\\.bar {}\n#\\3A hover {}\n#\\3A hover\\3A focus\\3A active {}\n#\\[attr\\=value\\] {}\n#f\\/o\\/o {}\n#f\\\\o\\\\o {}\n#f\\*o\\*o {}\n#f\\!o\\!o {}\n#f\\\'o\\\'o {}\n#f\\~o\\~o {}\n#f\\+o\\+o {}\n#-a-b-c- {}\n#a\\\\b {}\n\n@keyframes \\@mymove {\n    from {top: 0px;}\n    to {top: 200px;}\n}\n\n.foo {\n    animation-name: \\@mymove;\n    content: "\\21D3";\n}\n\n/* Ignore escape "\\" in CSS classes */\n.bar\\/baz {\n    animation-name: \\@mymove;\n    content: "\\21D3";\n}\n\n.grid {\n  grid-template-rows:\n    [row-1-00\\:00] auto;\n}\n'
        expected = '#♥ {\n}\n#© {\n}\n#“‘’” {\n}\n#☺☃ {\n}\n#⌘⌥ {\n}\n#𝄞♪♩♫♬ {\n}\n#💩 {\n}\n#\\? {\n}\n#\\@ {\n}\n#\\. {\n}\n#\\3A \\) {\n}\n#\\3A \\`\\( {\n}\n#\\31 23 {\n}\n#\\31 a2b3c {\n}\n#\\<p\\> {\n}\n#\\<\\>\\<\\<\\<\\>\\>\\<\\> {\n}\n#\\+\\+\\+\\+\\+\\+\\+\\+\\+\\+\\[\\>\\+\\+\\+\\+\\+\\+\\+\\>\\+\\+\\+\\+\\+\\+\\+\\+\\+\\+\\>\\+\\+\\+\\>\\+\\<\\<\\<\\<\\-\\]\\>\\+\\+\\.\\>\\+\\.\\+\\+\\+\\+\\+\\+\\+\\.\\.\\+\\+\\+\\.\\>\\+\\+\\.\\<\\<\\+\\+\\+\\+\\+\\+\\+\\+\\+\\+\\+\\+\\+\\+\\+\\.\\>\\.\\+\\+\\+\\.\\-\\-\\-\\-\\-\\-\\.\\-\\-\\-\\-\\-\\-\\-\\-\\.\\>\\+\\.\\>\\. {\n}\n#\\# {\n}\n#\\#\\# {\n}\n#\\#\\.\\#\\.\\# {\n}\n#\\#fake-id {\n} /* matches the element with id="#fake-id" */\n#\\_ {\n}\n#\\{\\} {\n}\n#\\.fake\\-class {\n}\n#foo\\.bar {\n}\n#\\3A hover {\n}\n#\\3A hover\\3A focus\\3A active {\n}\n#\\[attr\\=value\\] {\n}\n#f\\/o\\/o {\n}\n#f\\\\o\\\\o {\n}\n#f\\*o\\*o {\n}\n#f\\!o\\!o {\n}\n#f\\\'o\\\'o {\n}\n#f\\~o\\~o {\n}\n#f\\+o\\+o {\n}\n#-a-b-c- {\n}\n#a\\\\b {\n}\n\n@keyframes \\@mymove {\n  from {\n    top: 0px;\n  }\n  to {\n    top: 200px;\n  }\n}\n\n.foo {\n  animation-name: \\@mymove;\n  content: "\\21D3";\n}\n\n/* Ignore escape "\\" in CSS classes */\n.bar\\/baz {\n  animation-name: \\@mymove;\n  content: "\\21D3";\n}\n\n.grid {\n  grid-template-rows: [row-1-00\\:00] auto;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="character_escaping.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestColor:
    """Tests for color formatting."""

    def test_0000_color_level_4_css(self, prettier_binary):
        """Test: color-level-4.css"""
        input_code = '/* https://www.w3.org/TR/css-color-4 */\nfoo {\n  color: rgb(0, 128, 255);\n  color: rgba(0, 128, 255, 0.5);\n  color: hsl(198, 28%, 50%);\n  color: hsla(198, 28%, 50%, 0.5);\n  color: lab(56.29% 019.93 16.58 / 50%);\n  color: lch(56.29% 19.86 236.62 / 50%);\n  /* color(sRGB 0 0.50 1 / 50%); */\n}\n\nbar {\n  color: rgb(0 128 255);\n  color: rgb(0 128 255 / 50%);\n  color: hsl(198deg 28% 50%);\n  color: hsl(198deg 28% 50% / 50%);\n  color: lab(56.29% 019.93 16.58 / 50%);\n  color: lch(56.29% 19.86 236.62deg / 50%);\n}\n'
        expected = '/* https://www.w3.org/TR/css-color-4 */\nfoo {\n  color: rgb(0, 128, 255);\n  color: rgba(0, 128, 255, 0.5);\n  color: hsl(198, 28%, 50%);\n  color: hsla(198, 28%, 50%, 0.5);\n  color: lab(56.29% 019.93 16.58 / 50%);\n  color: lch(56.29% 19.86 236.62 / 50%);\n  /* color(sRGB 0 0.50 1 / 50%); */\n}\n\nbar {\n  color: rgb(0 128 255);\n  color: rgb(0 128 255 / 50%);\n  color: hsl(198deg 28% 50%);\n  color: hsl(198deg 28% 50% / 50%);\n  color: lab(56.29% 019.93 16.58 / 50%);\n  color: lch(56.29% 19.86 236.62deg / 50%);\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="color-level-4.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_functional_syntax_css(self, prettier_binary):
        """Test: functional-syntax.css"""
        input_code = '.foo {\n    color: rgb(255, 0, 153);\n    color: rgb(100%, 0%, 60%);\n    color: rgba(51, 170, 51, 0.1);\n    color: hsl(.75turn, 60%, 70%);\n    color: hsl(270 60% 50% / .15);\n    color: hsla(240, 100%, 50%, .05)\n}\n'
        expected = '.foo {\n  color: rgb(255, 0, 153);\n  color: rgb(100%, 0%, 60%);\n  color: rgba(51, 170, 51, 0.1);\n  color: hsl(0.75turn, 60%, 70%);\n  color: hsl(270 60% 50% / 0.15);\n  color: hsla(240, 100%, 50%, 0.05);\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="functional-syntax.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_whitespace_syntax_css(self, prettier_binary):
        """Test: whitespace-syntax.css"""
        input_code = '.foo {\n    color: rgba(51 170 51 / 0.4);\n    color: rgba(51 170 51 / 40%);\n    color: hsl(270 60% 50% / .15);\n    color: hsla(240 100% 50% / .05);\n    color: hsla(240 100% 50% / 5%);\n}\n'
        expected = '.foo {\n  color: rgba(51 170 51 / 0.4);\n  color: rgba(51 170 51 / 40%);\n  color: hsl(270 60% 50% / 0.15);\n  color: hsla(240 100% 50% / 0.05);\n  color: hsla(240 100% 50% / 5%);\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="whitespace-syntax.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestCombinator:
    """Tests for combinator formatting."""

    def test_0000_leading_css(self, prettier_binary):
        """Test: leading.css"""
        input_code = 'a {\n  > * {\n  }\n  &, > * {\n  }\n  + * {\n  }\n}\n'
        expected = 'a {\n  > * {\n  }\n  &,\n  > * {\n  }\n  + * {\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="leading.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestComments:
    """Tests for comments formatting."""

    def test_0000_test_17479_css(self, prettier_binary):
        """Test: 17479.css"""
        input_code = '.foo {\n  background-image:\n    linear-gradient(to top, blue, red 100%),\n    /* texture */\n    repeating-linear-gradient(90deg, pink, yellow 20px, green 20px, pink 40px),\n    repeating-linear-gradient(90deg, pink, yellow 20px, green 20px, pink 40px);\n\n  box-shadow: 2px 2px 4px gray,\n    /* long long long long long long long long long long long long comment */\n    /* long long long long long long long long long long long long comment */\n    1000px /* long long long long long long long long long long long long comment */ 1000px /* long long long long long long long long long comment */ 2px color(srgb 0.555555555 0.555555555 0.555555555),\n    100px -1px 2px lightgray;\n}\n'
        expected = '.foo {\n  background-image:\n    linear-gradient(to top, blue, red 100%),\n    /* texture */\n    repeating-linear-gradient(90deg, pink, yellow 20px, green 20px, pink 40px),\n    repeating-linear-gradient(90deg, pink, yellow 20px, green 20px, pink 40px);\n\n  box-shadow:\n    2px 2px 4px gray,\n    /* long long long long long long long long long long long long comment */\n    /* long long long long long long long long long long long long comment */\n    1000px\n      /* long long long long long long long long long long long long comment */\n      1000px /* long long long long long long long long long comment */ 2px\n      color(srgb 0.555555555 0.555555555 0.555555555),\n    100px -1px 2px lightgray;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="17479.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_at_rules_css(self, prettier_binary):
        """Test: at-rules.css"""
        input_code = '@charset "utf-8"; /* comment 1 */\n\n@import /* comment 2 */ url("fineprint.css") /* comment 3 */ print /* comment 4 */; /* comment 5 */\n@import /* comment 6 */ url("bluish.css") /* comment 7 */ projection /* comment 8 */, /* comment 9 */ tv /* comment 10 */;\n/* comment 11 */ @import /* comment 12 */\n    /* comment 13 */ url("bluish.css") /* comment 14 */\n    /* comment 15 */ projection /* comment 16 */,\n    /* comment 17 */ tv /* comment 18 */; /* comment 19 */\n/* comment 20 */\n@import/* comment 21 */url("bluish.css")/* comment 22 */projection/* comment 23 */,/* comment 24 */tv/* comment 25 */;\n@import /* comment 26 */\'custom.css\'/* comment 27 */;/* comment 28 */\n@import /* comment 29 */ url(\'landscape.css\') /* comment 30 */ screen /* comment 31 */ and /* comment 32 */ (/* comment 33 */orientation/* comment 34 */:/* comment 35 */landscape/* comment 36 */)/* comment 37 */;\n\n@namespace /* comment 38 */ url(http://www.w3.org/1999/xhtml) /* comment 39 */ ;\n@namespace /* comment 40 */ svg /* comment 41 */ url(http://www.w3.org/2000/svg) /* comment 42 */;\n\n@keyframes /* comment 43 */ slidein /* comment 44 */ {}\n\n/* comment 45 */ @font-feature-values /* comment 46 */ Font Two /* comment 47 */ { /* comment 48 */\n    /* comment 49 */ @styleset /* comment 50 */ { /* comment 51 */\n        nice-style: 4;\n    /* comment 52 */ } /* comment 53 */\n/* comment 54 */ }  /* comment 55 */\n\n/* comment 56 */ @counter-style /* comment 57 */ thumbs /* comment 58 */ {}\n\n/* comment 59 */ @viewport /* comment 60 */ {}\n\n@page /* comment 61 */ {}\n@page /* comment 62 */ :first /* comment 63 */ {}\n@page /* comment 64 */ vertical /* comment 65 */ {}\n\n/* comment 66 */ @media /* comment 67 */ print /* comment 68 */ {}\n@media /* comment 69 */ screen /* comment 70 */ , /* comment 71 */ print /* comment 72 */ {} /* comment 73 */\n@media /* comment 74 */ only /* comment 75 */ screen /* comment 76 */ and /* comment 77 */ ( /* comment 78 */ min-width /* comment 79 */ : /* comment 80 */ 320px /* comment 81 */ ) /* comment 82 */ and /* comment 83 */ ( /* comment 84 */ max-width /* comment 85 */ : /* comment 86 */ 480px /* comment 87 */ ) /* comment 88 */ and /* comment 89 */ ( /* comment 90 */ resolution /* comment 91 */ : /* comment 92 */ 150dpi /* comment 93 */ ) /* comment 94 */ {}\n@media/* comment 95 */only/* comment 96 */screen/* comment 97 */and/* comment 98 */(/* comment 99 */min-width/* comment 100 */:/* comment 101 */320px/* comment 102 */)/* comment 103 */and/* comment 104 */(/* comment 105 */max-width/* comment 106 */:/* comment 107 */480px/* comment 108 */)/* comment 109 */and/* comment 110 */(/* comment 111 */resolution/* comment 112 */:/* comment 113 */150dpi/* comment 114 */)/* comment 115 */{}\n/* comment 116 */@media/* comment 117 */\n    /* comment 118 */only/* comment 119 */\n    /* comment 120 */screen/* comment 121 */\n    /* comment 122 */and/* comment 123 */\n    /* comment 124 */(/* comment 125 */\n    /* comment 126 */min-width/* comment 127 */\n    /* comment 128 */:/* comment 129 */\n    /* comment 130 */320px/* comment 131 */\n    /* comment 132 */)/* comment 133 */\n    /* comment 134 */and/* comment 135 */\n    /* comment 136 */(/* comment 137 */\n    /* comment 138 */max-width/* comment 139 */\n    /* comment 140 */:/* comment 141 */\n    /* comment 142 */480px/* comment 143 */\n    /* comment 144 */)/* comment 145 */\n    /* comment 146 */and/* comment 147 */\n    /* comment 148 */(/* comment 149 */\n    /* comment 150 */resolution/* comment 151 */\n    /* comment 152 */:/* comment 153 */\n    /* comment 154 */150dpi/* comment 155 */\n    /* comment 156 */)/* comment 157 */\n    /* comment 158 */{}/* comment 159 */\n\n@supports /* comment 160 */ ( /* comment 161 */ display /* comment 162 */ : /* comment 163 */ flex /* comment 164 */ ) /* comment 165 */ {}\n@supports /* comment 166 */ not /* comment 167 */ ( /* comment 168 */ display /* comment 169 */ : /* comment 170 */ flex /* comment 171 */ ) /* comment 172 */ {}\n@supports /* comment 173 */ (/* comment 174 */ display /* comment 175 */ : /* comment 176 */ table-cell /* comment 177 */ ) /* comment 178 */ and /* comment 179 */ ( /* comment 180 */ display /* comment 181 */ : /* comment 182 */ list-item /* comment 183 */ ) /* comment 184 */ and /* comment 185 */ ( /* comment 186 */display /* comment 187 */ : /* comment 188 */ run-in /* comment 189 */ ) /* comment 190 */ {}\n@supports /* comment 191 */ (/* comment 192 */ --foo /* comment 193 */ : /* comment 194 */ green /* comment 195 */ ) /* comment 196 */ {}\n\n/* comment 197 */ @supports /* comment 198 */ ( /* comment 199 */ display /* comment 200 */ : /* comment 201 */ flex /* comment 202 */ ) /* comment 203 */ {\n    /* comment 204 */ @media /* comment 205 */ screen /* comment 206 */ and /* comment 207 */ ( /* comment 208 */ min-width /* comment 209 */ : /* comment 210 */ 900px /* comment 211 */ ) /* comment 212 */ {\n    /* comment 213 */ } /* comment 214 */\n/* comment 215 */ } /* comment 216 */\n\n'
        expected = '@charset "utf-8"; /* comment 1 */\n\n@import /* comment 2 */ url("fineprint.css") /* comment 3 */ print\n  /* comment 4 */; /* comment 5 */\n@import /* comment 6 */ url("bluish.css") /* comment 7 */ projection\n    /* comment 8 */,\n  /* comment 9 */ tv /* comment 10 */;\n/* comment 11 */\n@import /* comment 12 */ /* comment 13 */ url("bluish.css") /* comment 14 */\n    /* comment 15 */ projection /* comment 16 */,\n  /* comment 17 */ tv /* comment 18 */; /* comment 19 */\n/* comment 20 */\n@import /* comment 21 */ url("bluish.css") /* comment 22 */ projection\n    /* comment 23 */,\n  /* comment 24 */ tv /* comment 25 */;\n@import /* comment 26 */ "custom.css" /* comment 27 */; /* comment 28 */\n@import /* comment 29 */ url("landscape.css") /* comment 30 */ screen\n  /* comment 31 */ and /* comment 32 */\n  (\n    /* comment 33 */ orientation /* comment 34 */: /* comment 35 */ landscape\n      /* comment 36 */\n  )\n  /* comment 37 */;\n\n@namespace /* comment 38 */ url(http://www.w3.org/1999/xhtml) /* comment 39 */;\n@namespace /* comment 40 */ svg /* comment 41 */ url(http://www.w3.org/2000/svg) /* comment 42 */;\n\n@keyframes /* comment 43 */ slidein /* comment 44 */ {\n}\n\n/* comment 45 */\n@font-feature-values /* comment 46 */ Font Two /* comment 47 */ {\n  /* comment 48 */\n  /* comment 49 */\n  @styleset /* comment 50 */ {\n    /* comment 51 */\n    nice-style: 4;\n    /* comment 52 */\n  } /* comment 53 */\n  /* comment 54 */\n} /* comment 55 */\n\n/* comment 56 */\n@counter-style /* comment 57 */ thumbs /* comment 58 */ {\n}\n\n/* comment 59 */\n@viewport /* comment 60 */ {\n}\n\n@page /* comment 61 */ {\n}\n@page /* comment 62 */ :first /* comment 63 */ {\n}\n@page /* comment 64 */ vertical /* comment 65 */ {\n}\n\n/* comment 66 */\n@media /* comment 67 */ print /* comment 68 */ {\n}\n@media /* comment 69 */ screen /* comment 70 */,\n  /* comment 71 */ print /* comment 72 */ {\n} /* comment 73 */\n@media /* comment 74 */ only /* comment 75 */ screen /* comment 76 */ and /* comment 77 */ (/* comment 78 */ min-width /* comment 79 */: /* comment 80 */ 320px /* comment 81 */) /* comment 82 */ and /* comment 83 */ (/* comment 84 */ max-width /* comment 85 */: /* comment 86 */ 480px /* comment 87 */) /* comment 88 */ and /* comment 89 */ (/* comment 90 */ resolution /* comment 91 */: /* comment 92 */ 150dpi /* comment 93 */) /* comment 94 */ {\n}\n@media /* comment 95 */only/* comment 96 */screen/* comment 97 */and/* comment 98 */(/* comment 99 */min-width/* comment 100 */:/* comment 101 */320px/* comment 102 */) /* comment 103 */and/* comment 104 */(/* comment 105 */max-width/* comment 106 */:/* comment 107 */480px/* comment 108 */) /* comment 109 */and/* comment 110 */(/* comment 111 */resolution/* comment 112 */:/* comment 113 */150dpi/* comment 114 */) /* comment 115 */ {\n}\n/* comment 116 */\n@media /* comment 117 */ /* comment 118 */only/* comment 119 */ /* comment 120 */screen/* comment 121 */ /* comment 122 */and/* comment 123 */ /* comment 124 */(/* comment 125 */\n    /* comment 126 */min-width/* comment 127 */\n    /* comment 128 */:/* comment 129 */\n    /* comment 130 */320px/* comment 131 */\n    /* comment 132 */) /* comment 133 */ /* comment 134 */and/* comment 135 */ /* comment 136 */(/* comment 137 */\n    /* comment 138 */max-width/* comment 139 */\n    /* comment 140 */:/* comment 141 */\n    /* comment 142 */480px/* comment 143 */\n    /* comment 144 */) /* comment 145 */ /* comment 146 */and/* comment 147 */ /* comment 148 */(/* comment 149 */\n    /* comment 150 */resolution/* comment 151 */\n    /* comment 152 */:/* comment 153 */\n    /* comment 154 */150dpi/* comment 155 */\n    /* comment 156 */) /* comment 157 */ /* comment 158 */ {\n} /* comment 159 */\n\n@supports /* comment 160 */\n  (\n    /* comment 161 */ display /* comment 162 */: /* comment 163 */ flex\n      /* comment 164 */\n  )\n  /* comment 165 */ {\n}\n@supports /* comment 166 */ not /* comment 167 */\n  (\n    /* comment 168 */ display /* comment 169 */: /* comment 170 */ flex\n      /* comment 171 */\n  )\n  /* comment 172 */ {\n}\n@supports /* comment 173 */\n  (\n    /* comment 174 */ display /* comment 175 */: /* comment 176 */ table-cell\n      /* comment 177 */\n  )\n  /* comment 178 */ and /* comment 179 */\n  (\n    /* comment 180 */ display /* comment 181 */: /* comment 182 */ list-item\n      /* comment 183 */\n  )\n  /* comment 184 */ and /* comment 185 */\n  (\n    /* comment 186 */ display /* comment 187 */: /* comment 188 */ run-in\n      /* comment 189 */\n  )\n  /* comment 190 */ {\n}\n@supports /* comment 191 */\n  (\n    /* comment 192 */ --foo /* comment 193 */: /* comment 194 */ green\n      /* comment 195 */\n  )\n  /* comment 196 */ {\n}\n\n/* comment 197 */\n@supports /* comment 198 */\n  (\n    /* comment 199 */ display /* comment 200 */: /* comment 201 */ flex\n      /* comment 202 */\n  )\n  /* comment 203 */ {\n  /* comment 204 */\n  @media /* comment 205 */ screen /* comment 206 */ and /* comment 207 */ (/* comment 208 */ min-width /* comment 209 */: /* comment 210 */ 900px /* comment 211 */) /* comment 212 */ {\n    /* comment 213 */\n  } /* comment 214 */\n  /* comment 215 */\n} /* comment 216 */\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="at-rules.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_bug_css(self, prettier_binary):
        """Test: bug.css"""
        input_code = '/* Catchall baseclass */\n.glyphicon {\n}\n'
        expected = '/* Catchall baseclass */\n.glyphicon {\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="bug.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_declaration_css(self, prettier_binary):
        """Test: declaration.css"""
        input_code = 'a {\n    /* comment 1 */\n    /* comment 2 */ padding /* comment 3 */ : /* comment 4 */ 10px /* comment 5 */ 10px /* comment 6 */; /* comment 7 */\n    /* comment 8 */\n    transform: translate(/* comment 9 */ 10px /* comment 10 */);\n    color: /* comment 11 */ red /* comment 12 */ !important /* comment 13 */ ; /* comment 14 */\n    /* comment 15 */\n}\n\n@font-face {\n    font-family: "Prettier";\n    src: /* comment 16 */ local(/* comment 17 */ "Prettier" /* comment 18 */), /* comment 19 */\n        /* comment 20 */ url("http://prettier.com/font.woff") /* comment 21 */ ; /* comment 22 */\n}\n\n.foo {/* comment 23 */color/* comment 24 */:/* comment 25 */blue/* comment 26 */;/* comment 27 */transform/* comment 28 */:/* comment 29 */translate(/* comment 30 */10px/* comment 31 */)/* comment 32 */;/* comment 33 */}\n.foo { /* comment 34 */ color /* comment 35 */ : /* comment 36 */ blue /* comment 37 */ ; /* comment 38 */ transform /* comment 39 */ : /* comment 40 */ translate( /* comment 41 */ 10px /* comment 42 */ ) /* comment 43 */ ; /* comment 44 */ }\n.foo {\n    /* comment 45 */\n    /* comment 46 */ color  /* comment 47 */\n    /* comment 48 */\n    /* comment 49 */ :  /* comment 50 */\n    /* comment 51 */\n    /* comment 52 */ blue  /* comment 53 */\n    /* comment 54 */\n    /* comment 55 */ ;  /* comment 56 */\n    /* comment 57 */\n    /* comment 58 */ transform  /* comment 59 */\n    /* comment 60 */\n    /* comment 61 */ : /* comment 62 */\n    /* comment 63 */\n    /* comment 64 */ translate(  /* comment 65 */\n        /* comment 66 */\n        /* comment 67 */ 10px  /* comment 68 */\n        /* comment 69 */\n    /* comment 70 */ ) /* comment 71 */\n    /* comment 72 */\n    /* comment 73 */ ;  /* comment 74 */\n    /* comment 75 */\n}\n\nbody {/* comment 76 */}\nbody { /* comment 77 */ }\nbody\n{\n    /* comment 78 */\n}\nbody\n{\n    /* comment 79 */\n}\nbody\n{\n\n    /* comment 80 */\n\n}\n\n.tab-bar {\n    .tab {} /* comment 81 */\n}\n\n.selector {\n    /* comment 82 */\n    position: absolute;\n\n    /* comment 83 */\n    display: inline-block;\n\n    /* comment 84 */\n    background: #000;\n}\n'
        expected = 'a {\n  /* comment 1 */\n  /* comment 2 */\n  padding/* comment 3 */ : /* comment 4 */ 10px /* comment 5 */ 10px\n    /* comment 6 */; /* comment 7 */\n  /* comment 8 */\n  transform: translate(/* comment 9 */ 10px /* comment 10 */);\n  color: /* comment 11 */ red /* comment 12 */ !important /* comment 13 */ ; /* comment 14 */\n  /* comment 15 */\n}\n\n@font-face {\n  font-family: "Prettier";\n  src: /* comment 16 */\n    local(/* comment 17 */ "Prettier" /* comment 18 */),\n    /* comment 19 */ /* comment 20 */ url("http://prettier.com/font.woff")\n      /* comment 21 */; /* comment 22 */\n}\n\n.foo {\n  /* comment 23 */\n  color/* comment 24 */:/* comment 25 */ blue /* comment 26 */; /* comment 27 */\n  transform/* comment 28 */:/* comment 29 */ translate(\n      /* comment 30 */ 10px /* comment 31 */\n    )\n    /* comment 32 */; /* comment 33 */\n}\n.foo {\n  /* comment 34 */\n  color/* comment 35 */ : /* comment 36 */ blue /* comment 37 */; /* comment 38 */\n  transform/* comment 39 */ : /* comment 40 */ translate(\n      /* comment 41 */ 10px /* comment 42 */\n    )\n    /* comment 43 */; /* comment 44 */\n}\n.foo {\n  /* comment 45 */\n  /* comment 46 */\n  color/* comment 47 */\n    /* comment 48 */\n    /* comment 49 */ :  /* comment 50 */\n    /* comment 51 */\n    /* comment 52 */ blue\n    /* comment 53 */ /* comment 54 */ /* comment 55 */; /* comment 56 */\n  /* comment 57 */\n  /* comment 58 */\n  transform/* comment 59 */\n    /* comment 60 */\n    /* comment 61 */ : /* comment 62 */\n    /* comment 63 */\n    /* comment 64 */ translate(\n      /* comment 65 */ /* comment 66 */ /* comment 67 */ 10px /* comment 68 */\n        /* comment 69 */ /* comment 70 */\n    )\n    /* comment 71 */ /* comment 72 */ /* comment 73 */; /* comment 74 */\n  /* comment 75 */\n}\n\nbody {\n  /* comment 76 */\n}\nbody {\n  /* comment 77 */\n}\nbody {\n  /* comment 78 */\n}\nbody {\n  /* comment 79 */\n}\nbody {\n  /* comment 80 */\n}\n\n.tab-bar {\n  .tab {\n  } /* comment 81 */\n}\n\n.selector {\n  /* comment 82 */\n  position: absolute;\n\n  /* comment 83 */\n  display: inline-block;\n\n  /* comment 84 */\n  background: #000;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="declaration.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0004_prettier_ignore_css(self, prettier_binary):
        """Test: prettier-ignore.css"""
        input_code = 'foo {\n  /* prettier-ignore */\n  thing:     foo;\n  -ms-thing: foo;\n}\n'
        expected = 'foo {\n  /* prettier-ignore */\n  thing:     foo;\n  -ms-thing: foo;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="prettier-ignore.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0005_source_map_css(self, prettier_binary):
        """Test: source-map.css"""
        input_code = '.foo {\n    color: red;\n}\n\n/*# sourceMappingURL=file.css.map */\n'
        expected = '.foo {\n  color: red;\n}\n\n/*# sourceMappingURL=file.css.map */\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="source-map.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestCursor:
    """Tests for cursor formatting."""

    def test_0000_test_css(self, prettier_binary):
        """Test: test.css"""
        input_code = '.blah {\n  /* hloow  */\n  background-color: white;\n}\n'
        expected = '.blah {\n  /* hloow  */\n  background-color: white;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="test.css", cursorOffset=19
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestCustom_Properties:
    """Tests for custom-properties formatting."""

    def test_0000_test_17806_css(self, prettier_binary):
        """Test: 17806.css"""
        input_code = ':root {\n  --l: , #000;\n}\n'
        expected = ':root {\n  --l: , #000;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="17806.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestFill_Value:
    """Tests for fill-value formatting."""

    def test_0000_fill_css(self, prettier_binary):
        """Test: fill.css"""
        input_code = 'div {\n  border-left: 1px solid mix($warningBackgroundColors, $warningBorderColors, 50%);\n  $fontFamily: "Lato", -apple-system, "Helvetica Neue", Helvetica, Arial, sans-serif;\n}\n\n/* #4460 */\n.SearchBox {\n  box-shadow: 0 1rem 6rem rgba(0, 0, 0, 0.18), 0 0.3rem 1rem rgba(0, 0, 0, 0.17);\n}\n\n.SearchBox {\n  @include foo {\n    margin-left: sg-layout-width(logo-shopify) / 2 * -1 + sg-offset-x(page-nav) / 2;\n  }\n}\n\n.SearchBox {\n  box-shadow: 0 1rem 6rem rgba(0, 0, 0, 0.18), 0 0.3rem 1rem rgba(0, 0, 0, 0.17) !important;\n}\n\n.demo {\n  background-position: 0 0, 0 spacing(tight), spacing(tight) -1 * spacing(tight), -1 * spacing(tight) 0;\n}\n\n/* #4604 */\n.this-will-not-wrap {\n  background: transparent url(/long/path/to/dummy-image.svg) -1000px center no-repeat;\n}\n\n.this-will-wrap-correctly {\n  background: transparent url(/long/path/to/dummy-image.svg) 1000px center no-repeat;\n}\n\n.this-will-also-wrap-but-incorrectly {\n  background: transparent url(/even/longer/path/to/dummy-image.svg) -1000px center no-repeat;\n}\n\n'
        expected = 'div {\n  border-left: 1px solid\n    mix($warningBackgroundColors, $warningBorderColors, 50%);\n  $fontFamily:\n    "Lato",\n    -apple-system,\n    "Helvetica Neue",\n    Helvetica,\n    Arial,\n    sans-serif;\n}\n\n/* #4460 */\n.SearchBox {\n  box-shadow:\n    0 1rem 6rem rgba(0, 0, 0, 0.18),\n    0 0.3rem 1rem rgba(0, 0, 0, 0.17);\n}\n\n.SearchBox {\n  @include foo {\n    margin-left: sg-layout-width(logo-shopify) / 2 * -1 +\n      sg-offset-x(page-nav) / 2;\n  }\n}\n\n.SearchBox {\n  box-shadow:\n    0 1rem 6rem rgba(0, 0, 0, 0.18),\n    0 0.3rem 1rem rgba(0, 0, 0, 0.17) !important;\n}\n\n.demo {\n  background-position:\n    0 0,\n    0 spacing(tight),\n    spacing(tight) -1 * spacing(tight),\n    -1 * spacing(tight) 0;\n}\n\n/* #4604 */\n.this-will-not-wrap {\n  background: transparent url(/long/path/to/dummy-image.svg) -1000px center\n    no-repeat;\n}\n\n.this-will-wrap-correctly {\n  background: transparent url(/long/path/to/dummy-image.svg) 1000px center\n    no-repeat;\n}\n\n.this-will-also-wrap-but-incorrectly {\n  background: transparent url(/even/longer/path/to/dummy-image.svg) -1000px\n    center no-repeat;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="fill.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestFont:
    """Tests for font formatting."""

    def test_0000_font_css(self, prettier_binary):
        """Test: font.css"""
        input_code = '.font {\n  /* No space */\n  font: 1rem/1;\n  --custom-font: 1rem/1;\n  font: var(--size)/2;\n  --custom-font: var(--size)/2;\n  font: calc(var(--size)/2)/2;\n  font: min(1px, 2px)/2;\n  font: max(1px, 2px)/2;\n  font: clamp(1px, 2px, 3px)/2;\n\n  /* Space around */\n  font: 1rem   /   1;\n  --font: 1rem   /   1;\n  font: --custom(1px)   /   2;\n  --font: --custom(1px)   /   2;\n  font: calc(var(--size)   /   2)   /   2;\n  font: min(1px, 2px)   /   2;\n  font: max(1px, 2px)   /   2;\n  font: clamp(1px, 2px, 3px)   /   2;\n  font: --custom(1px)   /   2;\n\n  /* Space before */\n  font: 1rem   /1;\n  --font: 1rem   /1;\n  font: --custom(1px)   /2; /* Bug*/\n  --font: --custom(1px)   /2; /* Bug*/\n\n  /* Space after */\n  font: 1rem/   1; /* Bug*/\n  --font: 1rem/   1; /* Bug*/\n  font: --custom(1px)/   2; /* Bug*/\n  --font: --custom(1px)/   2; /* Bug*/\n}\n'
        expected = '.font {\n  /* No space */\n  font: 1rem/1;\n  --custom-font: 1rem/1;\n  font: var(--size)/2;\n  --custom-font: var(--size)/2;\n  font: calc(var(--size)/2)/2;\n  font: min(1px, 2px)/2;\n  font: max(1px, 2px)/2;\n  font: clamp(1px, 2px, 3px)/2;\n\n  /* Space around */\n  font: 1rem / 1;\n  --font: 1rem / 1;\n  font: --custom(1px) / 2;\n  --font: --custom(1px) / 2;\n  font: calc(var(--size) / 2) / 2;\n  font: min(1px, 2px) / 2;\n  font: max(1px, 2px) / 2;\n  font: clamp(1px, 2px, 3px) / 2;\n  font: --custom(1px) / 2;\n\n  /* Space before */\n  font: 1rem /1;\n  --font: 1rem /1;\n  font: --custom(1px) / 2; /* Bug*/\n  --font: --custom(1px) / 2; /* Bug*/\n\n  /* Space after */\n  font: 1rem/1; /* Bug*/\n  --font: 1rem/1; /* Bug*/\n  font: --custom(1px)/2; /* Bug*/\n  --font: --custom(1px)/2; /* Bug*/\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="font.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestFront_Matter:
    """Tests for front-matter formatting."""

    def test_0000_custom_parser_css(self, prettier_binary):
        """Test: custom-parser.css"""
        input_code = '---mycustomparser\ntitle: Title\ndescription: Description\n---\n/* comment */\n.something \n{}\n'
        expected = '---mycustomparser\ntitle: Title\ndescription: Description\n---\n\n/* comment */\n.something {\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="custom-parser.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestImportant:
    """Tests for important formatting."""

    def test_0000_important_css(self, prettier_binary):
        """Test: important.css"""
        input_code = 'div {\n  max-height: none !important;\n}\n'
        expected = 'div {\n  max-height: none !important;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="important.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestIndent:
    """Tests for indent formatting."""

    def test_0000_indent_css(self, prettier_binary):
        """Test: indent.css"""
        input_code = 'div {\n  background: var(fig-light-02) url(/images/inset-shadow-east-ltr.png) 100% 0 repeat-y;\n  box-shadow: 0 0 1px 2px rgba(88, 144, 255, 0.75), 0 1px 1px rgba(0, 0, 0, 0.15);\n  padding-bottom: calc(var(ads-help-tray-footer-with-support-link-height) + var(ads-help-tray-header-height-new));\n}\n'
        expected = 'div {\n  background: var(fig-light-02) url(/images/inset-shadow-east-ltr.png) 100% 0\n    repeat-y;\n  box-shadow:\n    0 0 1px 2px rgba(88, 144, 255, 0.75),\n    0 1px 1px rgba(0, 0, 0, 0.15);\n  padding-bottom: calc(\n    var(ads-help-tray-footer-with-support-link-height) +\n      var(ads-help-tray-header-height-new)\n  );\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="indent.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestInline_Url:
    """Tests for inline-url formatting."""

    def test_0000_inline_url_css(self, prettier_binary):
        """Test: inline_url.css"""
        input_code = '.stringContentIsNotModifiedEvenIfInvalid {\n  background: url(\'@images\');\n  background: url("$images");\n  background: url(\'/+0PX!/"\\a?~^[]{} $%#\');\n  background: url("/+0PX!/\'\\a?~^[]{} $%#");\n  background: url(\n    "whitespace-around-string"\n  );\n}\n\n.validUnquotedUrls {\n  background: url(\n    whitespace-around-string\n  );\n  background-image: url(/images/product/simple_product_manager/breadcrumb/chevron_right.png);\n  background-image: url(data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mO4/B8AAqgB0yr7dJgAAAAASUVORK5CYII=);\n  background-image: url(data:application/font-woff;charset=utf-8;base64,ThisIsNormalBut/+0ThisIsLowerCased);\n  background: url(data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mO4/B8AAqgB0yr7dJgAAAAASUVORK5CYII=) center center no-repeat;\n  background: url(data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20width=%229%22%20height=%229%22%3E%3Cpath%20d=%22M0%203h3%22%20stroke=%22red%22/%3E%3C/svg%3E);\n  offset-path: url(#path);\n  background: url(data/+0ThisShouldNotBeLowerCased);\n  background: url(https://foo/A*3I8oSY6AKRMAAAAAAAAAAABkARQnAQ);\n  background: url(https://example.com/some/quite,long,url,with,commas.jpg);\n  background: url(http://123.example.com);\n}\n@import url(https://fonts.googleapis.com/css?family=Roboto:100,300,400,500,700,900&display=swap);\n\n.validUnqotedUrlsThatAreParsedByLess {\n  background: url(@foo);\n}\n\n.validUnquotedUrlsThatAreParsedBySass {\n  background: url($foo);\n  background: url($foo+$bar);\n  background: url($foo*3);\n  background: url($foo/$bar);\n}\n\n.invalidUnquotedUrlsButWeParseThemAnyway {\n  background: url(--var(foo-bar,#dadce0));\n  -fb-sprite: url(fbglyph:cross-outline, fig-white);\n}\n\n.number {\n  background-image: url(http://123.com);\n  background: url(path/to/123.jpg);\n  background: url(#123.foo);\n  background: no-repeat center/80% url(http://123.com);\n  background: no-repeat center/80% url(path/to/123.jpg);\n  background: no-repeat center/80% url(#123.foo);\n}\n'
        expected = '.stringContentIsNotModifiedEvenIfInvalid {\n  background: url("@images");\n  background: url("$images");\n  background: url(\'/+0PX!/"\\a?~^[]{} $%#\');\n  background: url("/+0PX!/\'\\a?~^[]{} $%#");\n  background: url("whitespace-around-string");\n}\n\n.validUnquotedUrls {\n  background: url(whitespace-around-string);\n  background-image: url(/images/product/simple_product_manager/breadcrumb/chevron_right.png);\n  background-image: url(data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mO4/B8AAqgB0yr7dJgAAAAASUVORK5CYII=);\n  background-image: url(data:application/font-woff;charset=utf-8;base64,ThisIsNormalBut/+0ThisIsLowerCased);\n  background: url(data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mO4/B8AAqgB0yr7dJgAAAAASUVORK5CYII=)\n    center center no-repeat;\n  background: url(data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20width=%229%22%20height=%229%22%3E%3Cpath%20d=%22M0%203h3%22%20stroke=%22red%22/%3E%3C/svg%3E);\n  offset-path: url(#path);\n  background: url(data/+0ThisShouldNotBeLowerCased);\n  background: url(https://foo/A*3I8oSY6AKRMAAAAAAAAAAABkARQnAQ);\n  background: url(https://example.com/some/quite,long,url,with,commas.jpg);\n  background: url(http://123.example.com);\n}\n@import url(https://fonts.googleapis.com/css?family=Roboto:100,300,400,500,700,900&display=swap);\n\n.validUnqotedUrlsThatAreParsedByLess {\n  background: url(@foo);\n}\n\n.validUnquotedUrlsThatAreParsedBySass {\n  background: url($foo);\n  background: url($foo+$bar);\n  background: url($foo*3);\n  background: url($foo/$bar);\n}\n\n.invalidUnquotedUrlsButWeParseThemAnyway {\n  background: url(--var(foo-bar, #dadce0));\n  -fb-sprite: url(fbglyph:cross-outline, fig-white);\n}\n\n.number {\n  background-image: url(http://123.com);\n  background: url(path/to/123.jpg);\n  background: url(#123.foo);\n  background: no-repeat center/80% url(http://123.com);\n  background: no-repeat center/80% url(path/to/123.jpg);\n  background: no-repeat center/80% url(#123.foo);\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="inline_url.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestLong_Rule:
    """Tests for long-rule formatting."""

    def test_0000_long_rule_css(self, prettier_binary):
        """Test: long_rule.css"""
        input_code = '.nuclide-resize-sensitive-container-sensor,\n.nuclide-resize-sensitive-container-expand,\n.nuclide-resize-sensitive-container-shrink {\n}\n'
        expected = '.nuclide-resize-sensitive-container-sensor,\n.nuclide-resize-sensitive-container-expand,\n.nuclide-resize-sensitive-container-shrink {\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="long_rule.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestModules:
    """Tests for modules formatting."""

    def test_0000_modules_css(self, prettier_binary):
        """Test: modules.css"""
        input_code = '@value colors: \'./colors.css\';\n@value first, second, third from colors;\n\n.title {\n  @nest :global(h1)& {\n    background: red;\n  }\n}\n\n.className {\n  color: green;\n  background: red;\n}\n\n.otherClassName {\n  composes: className;\n  color: yellow;\n}\n\n.otherClassName {\n  composes: className from "./style.css";\n}\n\n.otherClassName {\n  composes: globalClassName from global;\n}\n\n:global {\n  .global-class-name {\n    color: green;\n  }\n}\n\n.root :global .text {\n  color: brown;\n  font-size: 24px;\n  font-family: helvetica, arial, sans-serif;\n  font-weight: 600;\n}\n\n:import("path/to/dep.css") {\n  localAlias: keyFromDep;\n}\n:export {\n  exportedKey: exportedValue;\n}\n\n@keyframes :global(spin) {\n  from {\n    transform: rotate(0deg);\n  }\n  to {\n    transform: rotate(360deg);\n  }\n}\n\n:export {\n  nest: {\n    myColor: blue;\n  }\n  myColor: red;\n}\n'
        expected = '@value colors: \'./colors.css\';\n@value first, second, third from colors;\n\n.title {\n  @nest :global(h1)& {\n    background: red;\n  }\n}\n\n.className {\n  color: green;\n  background: red;\n}\n\n.otherClassName {\n  composes: className;\n  color: yellow;\n}\n\n.otherClassName {\n  composes: className from "./style.css";\n}\n\n.otherClassName {\n  composes: globalClassName from global;\n}\n\n:global {\n  .global-class-name {\n    color: green;\n  }\n}\n\n.root :global .text {\n  color: brown;\n  font-size: 24px;\n  font-family: helvetica, arial, sans-serif;\n  font-weight: 600;\n}\n\n:import("path/to/dep.css") {\n  localAlias: keyFromDep;\n}\n:export {\n  exportedKey: exportedValue;\n}\n\n@keyframes :global(spin) {\n  from {\n    transform: rotate(0deg);\n  }\n  to {\n    transform: rotate(360deg);\n  }\n}\n\n:export {\n  nest: {\n    myColor: blue;\n  }\n  myColor: red;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="modules.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestParens:
    """Tests for parens formatting."""

    def test_0000_parens_css(self, prettier_binary):
        """Test: parens.css"""
        input_code = 'a {\n    prop1: func(1px,1px,1px,func(1px,1px,1px,func(1px,1px,1px)));\n    prop2: func( 1px ,1px ,1px ,func( 1px ,1px ,1px ,func( 1px ,1px ,1px ) ) );\n    prop3: func(1px, 1px, 1px, func(1px, 1px, 1px, func(1px, 1px, 1px)));\n    prop4: func( 1px , 1px , 1px , func( 1px , 1px , 1px , func( 1px , 1px , 1px ) ) );\n    prop5: func(  1px  ,  1px  ,  1px  ,  func(  1px  ,  1px  ,  1px  ,  func(  1px  ,  1px  ,  1px  )  )  );\n    prop6: func(\n        1px\n        ,\n        1px\n        ,\n        1px\n        ,\n        func(\n            1px\n            ,\n            1px\n            ,\n            1px\n            ,\n            func(\n                1px\n                ,\n                1px\n                ,\n                1px\n            )\n        )\n    );\n    prop7:\n        func(\n            1px\n            ,\n            1px\n            ,\n            1px\n            ,\n            func(\n                1px\n                ,\n                1px\n                ,\n                1px\n                ,\n                func(\n                    1px\n                    ,\n                    1px\n                    ,\n                    1px\n                )\n            )\n        );\n    prop8: very-very-very-very-very-very-vey-very-very-long-func(1px,1px,1px,very-very-very-very-very-very-vey-very-very-long-func(1px,1px,1px,very-very-very-very-very-very-vey-very-very-long-func(1px,1px,1px)));\n    prop9: very-very-very-very-very-very-vey-very-very-long-func(  1px  ,  1px  ,  1px  ,  very-very-very-very-very-very-vey-very-very-long-func(  1px  ,  1px  ,  1px  ,  very-very-very-very-very-very-vey-very-very-long-func(  1px  ,  1px  ,  1px  )  )  );\n    prop10:\n        very-very-very-very-very-very-vey-very-very-long-func(\n            1px\n            ,\n            1px\n            ,\n            1px\n            ,\n            very-very-very-very-very-very-vey-very-very-long-func(\n                1px\n                ,\n                1px\n                ,\n                1px,\n                very-very-very-very-very-very-vey-very-very-long-func(\n                    1px\n                    ,\n                    1px\n                    ,\n                    1px\n                )\n            )\n        );\n    prop11: very-very-very-very-very-very-vey-very-very-long-func(\n        1px\n        ,\n        1px\n        ,\n        1px\n        ,\n        very-very-very-very-very-very-vey-very-very-long-func(\n            1px\n            ,\n            1px\n            ,\n            1px,\n            very-very-very-very-very-very-vey-very-very-long-func(\n                1px\n                ,\n                1px\n                ,\n                1px\n            )\n        )\n    );\n}\n\n.foo {\n  --paddingC: calc(  var(  --widthB  )  /  2  );\n  content: attr(  data-title  );\n  color: var(  --main-bg-color  );\n  background-color: rgb(  255,  0,  0  );\n  background: element(  #css-source  );\n  padding-top: var(  --paddingC  );\n  margin: 1*1 (1)*1 1*(1) (1)*(1);\n  prop: -1*-1 -(-1)*-1 -1*-(-1) -(-1)*-(-1);\n  prop4: +1;\n  prop5: -1;\n  prop6: word + 1; /* word1 */\n  prop7: word - 1; /* word-1 */\n  prop8: +1 +1 +1 +1; /* +1 +1 +1 +1 */\n  prop9: -1 -1 -1 -1; /* -1 -1 -1 -1 */\n  prop10: (-1);\n  prop11: (+1);\n  prop12: 10px/8px;\n  prop13: round(1.5)/2 round(1.5) /2 round(1.5)/ 2 round(1.5) / 2;\n  prop14: 2/round(1.5) 2 /round(1.5) 2/ round(1.5) 2 / round(1.5);\n  prop15: (round(1.5)/2) (round(1.5) /2) (round(1.5)/ 2) (round(1.5) / 2);\n  prop16: (2/round(1.5)) (2 /round(1.5)) (2/ round(1.5)) (2 / round(1.5));\n  prop26: 8px/2px 8px /1 1/ 2px 1 / 2;\n  prop27: 8px/2px 8px/1 1/2px 1/2;\n  prop28: 8px / 2px 8px / 1 1 / 2px 1 / 2;\n  prop29: (8px/2px) (8px/1) (1/2px) (1/2);\n  prop30: (8px / 2px) (8px / 1) (1 / 2px) (1 / 2);\n  prop32: func(8px/2);\n  prop33: 5px + 8px/2px;\n  prop34: func(+20px, + 20px);\n  prop35: 1+1+1+1;\n  prop36: 1 + 1 + 1 + 1;\n  prop37: 1 +1 1 +1;\n  prop38: ++1;\n  prop39: ++(1);\n  prop40: --1;\n  prop41: --(1);\n  prop42: 1px+1px+1px+1px;\n  prop43: 1px + 1px + 1px + 1px;\n  prop44: -1+-1 -(-1)+-1 -1+-(-1) -(-1)+-(-1);\n  prop45: round(1.5)*2 round(1.5) *2 round(1.5)* 2 round(1.5) * 2;\n  prop46: 2*round(1.5) 2 *round(1.5) 2* round(1.5) 2 * round(1.5);\n  prop47: (round(1.5)*2) (round(1.5) *2) (round(1.5)* 2) (round(1.5) * 2);\n  prop48: (2*round(1.5)) (2 *round(1.5)) (2* round(1.5)) (2 * round(1.5));\n  prop57: round(1.5)+2 round(1.5) +2 round(1.5)+ 2 round(1.5) + 2;\n  prop58: 2+round(1.5) 2 +round(1.5) 2+ round(1.5) 2 + round(1.5);\n  prop59: (round(1.5)+2) (round(1.5) +2) (round(1.5)+ 2) (round(1.5) + 2);\n  prop60: (2+round(1.5)) (2 +round(1.5)) (2+ round(1.5)) (2 + round(1.5));\n  prop69: "test"+1 "test" +1 "test"+ 1 "test" + 1;\n  prop70: 1+"test" 1 +"test" 1+ "test" 1 + "test";\n  prop71: "test"-1 "test" -1 "test"- 1 "test" - 1;\n  prop72: 1-"test" 1 -"test" 1- "test" 1 - "test";\n  prop73: calc(100%*2px) calc(100% *2px) calc(100%* 2px) calc(100% * 2px);\n  prop74: calc(100%/2px) calc(100% /2px) calc(100%/ 2px) calc(100% / 2px);\n  prop75: calc(100%+2px) calc(100% +2px) calc(100%+ 2px) calc(100% + 2px);\n  prop76: calc(100%-2px) calc(100% -2px) calc(100%- 2px) calc(100% - 2px);\n  prop77: calc(-5px);\n  prop78: calc(+5px);\n  prop79: calc(-100px + 100px);\n  prop80: calc(+100px + 100px);\n  prop81: calc(100px  -  100px);\n  prop82: calc(100px  +  100px);\n}\n\n.bar {\n    prop1: attr(data-foo);\n    prop2: attr( data-foo );\n    prop3: attr(  data-foo  );\n    prop4: attr(\n        data-foo\n    );\n    prop5: attr(\n        data-foo\n    );\n    prop6:\n        attr(data-foo);\n    prop7:\n        attr(\n            data-foo\n        );\n    prop8:\n    attr(\n    data-foo\n    )\n    ;\n    prop9:"("attr(title)")";\n    prop10: "(" attr( title ) ")";\n    prop11:  "("  attr(  title  )  ")";\n    prop12: "("\n        attr(title)\n    ")";\n    prop13:\n        "("\n        attr(title)\n        ")";\n    prop14:\n        "("\n        attr(\n            title\n        )\n        ")";\n    prop15:\n    "("\n    attr(\n    title\n    )\n    ")"\n    ;\n    prop16: attr(length em);\n    prop17: attr(length  em);\n    prop18: attr(length   em);\n    prop19: attr(\n        length\n        em\n    );\n    prop20:attr(data-size em,20);\n    prop21: attr( data-size em , 20 );\n    prop22:  attr(  data-size  em  ,  20  );\n    prop23: attr(\n        data-size em,\n        20\n    );\n    prop24:\n        attr(\n            data-size em,\n            20\n        );\n    prop25:\n    attr(\n    data-size\n    em,\n    20\n    )\n    ;\n}\n\n.bar {\n    filter: progid:DXImageTransform.Microsoft.gradient(enabled=\'false\',startColorstr=\'#fff\',endColorstr=\'#000\');\n    filter: progid:DXImageTransform.Microsoft.Shadow(color=\'#042b47\', Direction=45, Strength=6) progid:DXImageTransform.Microsoft.Shadow(color=\'#042b47\', Direction=135, Strength=6);\n    -ms-filter: "progid:DXImageTransform.Microsoft.gradient(startColorstr=#fad59f, endColorstr=#fa9907)";\n}\n\n.unicode-ranges\n{\n    /* <unicode-range> values */\n    unicode-range: U+26;               /* single codepoint */\n    unicode-range: U+0-7F;\n    unicode-range: U+0025-00FF;        /* codepoint range */\n    unicode-range: U+4??;              /* wildcard range */\n    unicode-range: U+0025-00FF, U+4??; /* multiple values */\n}\n'
        expected = 'a {\n  prop1: func(1px, 1px, 1px, func(1px, 1px, 1px, func(1px, 1px, 1px)));\n  prop2: func(1px, 1px, 1px, func(1px, 1px, 1px, func(1px, 1px, 1px)));\n  prop3: func(1px, 1px, 1px, func(1px, 1px, 1px, func(1px, 1px, 1px)));\n  prop4: func(1px, 1px, 1px, func(1px, 1px, 1px, func(1px, 1px, 1px)));\n  prop5: func(1px, 1px, 1px, func(1px, 1px, 1px, func(1px, 1px, 1px)));\n  prop6: func(1px, 1px, 1px, func(1px, 1px, 1px, func(1px, 1px, 1px)));\n  prop7: func(1px, 1px, 1px, func(1px, 1px, 1px, func(1px, 1px, 1px)));\n  prop8: very-very-very-very-very-very-vey-very-very-long-func(\n    1px,\n    1px,\n    1px,\n    very-very-very-very-very-very-vey-very-very-long-func(\n      1px,\n      1px,\n      1px,\n      very-very-very-very-very-very-vey-very-very-long-func(1px, 1px, 1px)\n    )\n  );\n  prop9: very-very-very-very-very-very-vey-very-very-long-func(\n    1px,\n    1px,\n    1px,\n    very-very-very-very-very-very-vey-very-very-long-func(\n      1px,\n      1px,\n      1px,\n      very-very-very-very-very-very-vey-very-very-long-func(1px, 1px, 1px)\n    )\n  );\n  prop10: very-very-very-very-very-very-vey-very-very-long-func(\n    1px,\n    1px,\n    1px,\n    very-very-very-very-very-very-vey-very-very-long-func(\n      1px,\n      1px,\n      1px,\n      very-very-very-very-very-very-vey-very-very-long-func(1px, 1px, 1px)\n    )\n  );\n  prop11: very-very-very-very-very-very-vey-very-very-long-func(\n    1px,\n    1px,\n    1px,\n    very-very-very-very-very-very-vey-very-very-long-func(\n      1px,\n      1px,\n      1px,\n      very-very-very-very-very-very-vey-very-very-long-func(1px, 1px, 1px)\n    )\n  );\n}\n\n.foo {\n  --paddingC: calc(var(--widthB) / 2);\n  content: attr(data-title);\n  color: var(--main-bg-color);\n  background-color: rgb(255, 0, 0);\n  background: element(#css-source);\n  padding-top: var(--paddingC);\n  margin: 1 * 1 (1) * 1 1 * (1) (1) * (1);\n  prop: -1 * -1 - (-1) * -1 -1 * -(-1) - (-1) * -(-1);\n  prop4: +1;\n  prop5: -1;\n  prop6: word + 1; /* word1 */\n  prop7: word - 1; /* word-1 */\n  prop8: +1 +1 +1 +1; /* +1 +1 +1 +1 */\n  prop9: -1 -1 -1 -1; /* -1 -1 -1 -1 */\n  prop10: (-1);\n  prop11: (+1);\n  prop12: 10px/8px;\n  prop13: round(1.5) / 2 round(1.5) / 2 round(1.5) / 2 round(1.5) / 2;\n  prop14: 2 / round(1.5) 2 / round(1.5) 2 / round(1.5) 2 / round(1.5);\n  prop15: (round(1.5) / 2) (round(1.5) / 2) (round(1.5) / 2) (round(1.5) / 2);\n  prop16: (2 / round(1.5)) (2 / round(1.5)) (2 / round(1.5)) (2 / round(1.5));\n  prop26: 8px/2px 8px /1 1/ 2px 1 / 2;\n  prop27: 8px/2px 8px/1 1/2px 1/2;\n  prop28: 8px / 2px 8px / 1 1 / 2px 1 / 2;\n  prop29: (8px/2px) (8px/1) (1/2px) (1/2);\n  prop30: (8px / 2px) (8px / 1) (1 / 2px) (1 / 2);\n  prop32: func(8px/2);\n  prop33: 5px + 8px/2px;\n  prop34: func(+20px, +20px);\n  prop35: 1+1+1+1;\n  prop36: 1 + 1 + 1 + 1;\n  prop37: 1 +1 1 +1;\n  prop38: ++1;\n  prop39: ++(1);\n  prop40: --1;\n  prop41: --(1);\n  prop42: 1px+1px+1px+1px;\n  prop43: 1px + 1px + 1px + 1px;\n  prop44: -1+-1 - (-1)+-1 -1+-(-1) - (-1)+-(-1);\n  prop45: round(1.5) * 2 round(1.5) * 2 round(1.5) * 2 round(1.5) * 2;\n  prop46: 2 * round(1.5) 2 * round(1.5) 2 * round(1.5) 2 * round(1.5);\n  prop47: (round(1.5) * 2) (round(1.5) * 2) (round(1.5) * 2) (round(1.5) * 2);\n  prop48: (2 * round(1.5)) (2 * round(1.5)) (2 * round(1.5)) (2 * round(1.5));\n  prop57: round(1.5) + 2 round(1.5) + 2 round(1.5) + 2 round(1.5) + 2;\n  prop58: 2 + round(1.5) 2 + round(1.5) 2 + round(1.5) 2 + round(1.5);\n  prop59: (round(1.5) + 2) (round(1.5) + 2) (round(1.5) + 2) (round(1.5) + 2);\n  prop60: (2 + round(1.5)) (2 + round(1.5)) (2 + round(1.5)) (2 + round(1.5));\n  prop69: "test"+1 "test" +1 "test"+ 1 "test" + 1;\n  prop70: 1+"test" 1 +"test" 1+ "test" 1 + "test";\n  prop71: "test"-1 "test" -1 "test"- 1 "test" - 1;\n  prop72: 1-"test" 1 -"test" 1- "test" 1 - "test";\n  prop73: calc(100% * 2px) calc(100% * 2px) calc(100% * 2px) calc(100% * 2px);\n  prop74: calc(100% / 2px) calc(100% / 2px) calc(100% / 2px) calc(100% / 2px);\n  prop75: calc(100%+2px) calc(100% +2px) calc(100%+ 2px) calc(100% + 2px);\n  prop76: calc(100%-2px) calc(100% -2px) calc(100%- 2px) calc(100% - 2px);\n  prop77: calc(-5px);\n  prop78: calc(+5px);\n  prop79: calc(-100px + 100px);\n  prop80: calc(+100px + 100px);\n  prop81: calc(100px - 100px);\n  prop82: calc(100px + 100px);\n}\n\n.bar {\n  prop1: attr(data-foo);\n  prop2: attr(data-foo);\n  prop3: attr(data-foo);\n  prop4: attr(data-foo);\n  prop5: attr(data-foo);\n  prop6: attr(data-foo);\n  prop7: attr(data-foo);\n  prop8: attr(data-foo);\n  prop9: "(" attr(title) ")";\n  prop10: "(" attr(title) ")";\n  prop11: "(" attr(title) ")";\n  prop12: "(" attr(title) ")";\n  prop13: "(" attr(title) ")";\n  prop14: "(" attr(title) ")";\n  prop15: "(" attr(title) ")";\n  prop16: attr(length em);\n  prop17: attr(length em);\n  prop18: attr(length em);\n  prop19: attr(length em);\n  prop20: attr(data-size em, 20);\n  prop21: attr(data-size em, 20);\n  prop22: attr(data-size em, 20);\n  prop23: attr(data-size em, 20);\n  prop24: attr(data-size em, 20);\n  prop25: attr(data-size em, 20);\n}\n\n.bar {\n  filter: progid:DXImageTransform.Microsoft.gradient(enabled=\'false\',startColorstr=\'#fff\',endColorstr=\'#000\');\n  filter: progid:DXImageTransform.Microsoft.Shadow(color=\'#042b47\', Direction=45, Strength=6) progid:DXImageTransform.Microsoft.Shadow(color=\'#042b47\', Direction=135, Strength=6);\n  -ms-filter: "progid:DXImageTransform.Microsoft.gradient(startColorstr=#fad59f, endColorstr=#fa9907)";\n}\n\n.unicode-ranges {\n  /* <unicode-range> values */\n  unicode-range: U+26; /* single codepoint */\n  unicode-range: U+0-7F;\n  unicode-range: U+0025-00FF; /* codepoint range */\n  unicode-range: U+4??; /* wildcard range */\n  unicode-range: U+0025-00FF, U+4??; /* multiple values */\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="parens.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestPostcss_8_Improment:
    """Tests for postcss-8-improment formatting."""

    def test_0000_test_css(self, prettier_binary):
        """Test: test.css"""
        input_code = '/*\nThis test is copied from `postcss@8` release note\n\nhttps://github.com/postcss/postcss/releases/tag/8.0.0\n*/\n\n:root {\n  --empty: ;\n  --JSON: [1, "2", {"three": {"a":1}}, [4]];\n  --javascript: function(rule) { console.log(rule) };\n}\n\n@supports (--element(".minwidth", { "minWidth": 300 })) {\n  [--self] {\n    background: greenyellow;\n  }\n}\n'
        expected = '/*\nThis test is copied from `postcss@8` release note\n\nhttps://github.com/postcss/postcss/releases/tag/8.0.0\n*/\n\n:root {\n  --empty: ;\n  --JSON: [1, "2", {"three": {"a":1}}, [4]];\n  --javascript: function(rule) { console.log(rule) };\n}\n\n@supports (--element(".minwidth", { "minWidth": 300 })) {\n  [--self] {\n    background: greenyellow;\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="test.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestPostcss_Plugins:
    """Tests for postcss-plugins formatting."""

    def test_0000_postcss_nested_css(self, prettier_binary):
        """Test: postcss-nested.css"""
        input_code = '.phone {\n    &_title {\n        width: 500px;\n        @media (max-width: 500px) {\n            width: auto;\n        }\n        body.is_dark & {\n            color: white;\n        }\n    }\n    img {\n        display: block;\n    }\n}\n'
        expected = '.phone {\n  &_title {\n    width: 500px;\n    @media (max-width: 500px) {\n      width: auto;\n    }\n    body.is_dark & {\n      color: white;\n    }\n  }\n  img {\n    display: block;\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="postcss-nested.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_postcss_nesting_css(self, prettier_binary):
        """Test: postcss-nesting.css"""
        input_code = 'a {\n  order: 1;\n  @nest b & {\n    order: 2;\n  }\n  @nest c & {\n    order: 3;\n  }\n  @nest d & {\n    order: 4;\n  }\n  @nest e & {\n    order: 5;\n  }\n}\na {\n  order: 1;\n  @nest & b {\n    order: 2;\n  }\n  @nest & c {\n    order: 3;\n  }\n  @nest & d {\n    order: 4;\n  }\n  @nest & e {\n    order: 5;\n  }\n}\n\n.rule-1 {\n  order: 1;\n  @media screen, print {\n    order: 2;\n    &.rule-2 {\n      order: 3;\n      @media (max-width: 30em) {\n        order: 4;\n        @nest .rule-prefix & {\n          order: 5;\n        }\n        order: 6;\n      }\n      order: 7;\n    }\n    order: 8;\n  }\n  order: 9;\n}\n\na, b {\n  order: 1;\n  & c, & d {\n    order: 2;\n    & e, & f {\n      order: 3;\n    }\n    order: 4;\n  }\n  order: 5;\n}\na, b {\n  order: 1;\n  @nest & c, & d {\n    order: 2;\n    @nest & e, & f {\n      order: 3;\n    }\n    order: 4;\n  }\n  order: 5;\n}\n\na {\n  & b {\n    & c {\n      order: 1;\n    }\n  }\n}\nd {\n  order: 2;\n  & e {\n    order: 3;\n  }\n}\nf {\n  & g {\n    order: 4;\n  }\n  order: 5;\n}\na {\n  @nest & b {\n    @nest & c {\n      order: 1;\n    }\n  }\n}\nd {\n  order: 2;\n  @nest & e {\n    order: 3;\n  }\n}\nf {\n  @nest & g {\n    order: 4;\n  }\n  order: 5;\n}\n\na, b {\n  order: 1;\n  c, d {\n    order: 2;\n  }\n}\n& e {\n  order: 3;\n}\nf {\n  & g & {\n    order: 4;\n  }\n  &h {\n    order: 5;\n  }\n}\na, b {\n  order: 1;\n  @nest c, d {\n    order: 2;\n  }\n}\n@nest & e {\n  order: 3;\n}\nf {\n  @nest & g & {\n    order: 4;\n  }\n  @nest &h {\n    order: 5;\n  }\n}\n\na {\n  order: 1;\n  @media (min-width: 100px) {\n    order: 2;\n    @media (max-width: 200px) {\n      order: 3;\n    }\n    & b {\n      @media (max-width: 200px) {\n        order: 4;\n      }\n    }\n  }\n  @media screen, print and speech {\n    @media (max-width: 300px), (min-aspect-ratio: 16/9) {\n      order: 5;\n      & c {\n        order: 6;\n      }\n    }\n  }\n}\na {\n  order: 1;\n  @media (min-width: 100px) {\n    order: 2;\n    @media (max-width: 200px) {\n      order: 3;\n    }\n    @nest & b {\n      @media (max-width: 200px) {\n        order: 4;\n      }\n    }\n  }\n  @media screen, print and speech {\n    @media (max-width: 300px), (min-aspect-ratio: 16/9) {\n      order: 5;\n      @nest & c {\n        order: 6;\n      }\n    }\n  }\n}\na {\n  order: 1;\n  @nest very-very-very-very-very-very-very-very-very-long-selector &, very-very-very-very-very-very-very-very-very-long-selector & {\n    order: 2;\n  }\n  @nest very-very-very-very-very-very-very-very-very-long-selector + very-very-very-very-very-very-very-very-very-long-selector  &, very-very-very-very-very-very-very-very-very-long-selector very-very-very-very-very-very-very-very-very-long-selector & {\n    order: 2;\n  }\n}\n'
        expected = 'a {\n  order: 1;\n  @nest b & {\n    order: 2;\n  }\n  @nest c & {\n    order: 3;\n  }\n  @nest d & {\n    order: 4;\n  }\n  @nest e & {\n    order: 5;\n  }\n}\na {\n  order: 1;\n  @nest & b {\n    order: 2;\n  }\n  @nest & c {\n    order: 3;\n  }\n  @nest & d {\n    order: 4;\n  }\n  @nest & e {\n    order: 5;\n  }\n}\n\n.rule-1 {\n  order: 1;\n  @media screen, print {\n    order: 2;\n    &.rule-2 {\n      order: 3;\n      @media (max-width: 30em) {\n        order: 4;\n        @nest .rule-prefix & {\n          order: 5;\n        }\n        order: 6;\n      }\n      order: 7;\n    }\n    order: 8;\n  }\n  order: 9;\n}\n\na,\nb {\n  order: 1;\n  & c,\n  & d {\n    order: 2;\n    & e,\n    & f {\n      order: 3;\n    }\n    order: 4;\n  }\n  order: 5;\n}\na,\nb {\n  order: 1;\n  @nest & c, & d {\n    order: 2;\n    @nest & e, & f {\n      order: 3;\n    }\n    order: 4;\n  }\n  order: 5;\n}\n\na {\n  & b {\n    & c {\n      order: 1;\n    }\n  }\n}\nd {\n  order: 2;\n  & e {\n    order: 3;\n  }\n}\nf {\n  & g {\n    order: 4;\n  }\n  order: 5;\n}\na {\n  @nest & b {\n    @nest & c {\n      order: 1;\n    }\n  }\n}\nd {\n  order: 2;\n  @nest & e {\n    order: 3;\n  }\n}\nf {\n  @nest & g {\n    order: 4;\n  }\n  order: 5;\n}\n\na,\nb {\n  order: 1;\n  c,\n  d {\n    order: 2;\n  }\n}\n& e {\n  order: 3;\n}\nf {\n  & g & {\n    order: 4;\n  }\n  &h {\n    order: 5;\n  }\n}\na,\nb {\n  order: 1;\n  @nest c, d {\n    order: 2;\n  }\n}\n@nest & e {\n  order: 3;\n}\nf {\n  @nest & g & {\n    order: 4;\n  }\n  @nest &h {\n    order: 5;\n  }\n}\n\na {\n  order: 1;\n  @media (min-width: 100px) {\n    order: 2;\n    @media (max-width: 200px) {\n      order: 3;\n    }\n    & b {\n      @media (max-width: 200px) {\n        order: 4;\n      }\n    }\n  }\n  @media screen, print and speech {\n    @media (max-width: 300px), (min-aspect-ratio: 16/9) {\n      order: 5;\n      & c {\n        order: 6;\n      }\n    }\n  }\n}\na {\n  order: 1;\n  @media (min-width: 100px) {\n    order: 2;\n    @media (max-width: 200px) {\n      order: 3;\n    }\n    @nest & b {\n      @media (max-width: 200px) {\n        order: 4;\n      }\n    }\n  }\n  @media screen, print and speech {\n    @media (max-width: 300px), (min-aspect-ratio: 16/9) {\n      order: 5;\n      @nest & c {\n        order: 6;\n      }\n    }\n  }\n}\na {\n  order: 1;\n  @nest very-very-very-very-very-very-very-very-very-long-selector &,\n    very-very-very-very-very-very-very-very-very-long-selector & {\n    order: 2;\n  }\n  @nest very-very-very-very-very-very-very-very-very-long-selector\n      + very-very-very-very-very-very-very-very-very-long-selector\n      &,\n    very-very-very-very-very-very-very-very-very-long-selector\n      very-very-very-very-very-very-very-very-very-long-selector\n      & {\n    order: 2;\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="postcss-nesting.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestPrefix:
    """Tests for prefix formatting."""

    def test_0000_prefix_css(self, prettier_binary):
        """Test: prefix.css"""
        input_code = 'div {\n  margin-left: -@leftMargin;\n  transform: translateY(-@offset);\n}\n'
        expected = 'div {\n  margin-left: -@leftMargin;\n  transform: translateY(-@offset);\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="prefix.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestPseudo_Call:
    """Tests for pseudo-call formatting."""

    def test_0000_indent_css(self, prettier_binary):
        """Test: indent.css"""
        input_code = ':where(input:not([type="button"], [type="reset"], [type="submit"]), textarea, select) {\n    /* CSS here */\n}\n\n.foooooooooooooooooooo :where(input:not([type="button"], [type="reset"], [type="submit"]), textarea, select) {\n    /* CSS here */\n}\n\n:is(input:not([type="button"], [type="reset"], [type="submit"]), textarea, select) {\n    /* CSS here */\n}\n\n.foooooooooooooooooooo :is(input:not([type="button"], [type="reset"], [type="submit"]), textarea, select) {\n    /* CSS here */\n}\n\n:not(input:not([type="button"], [type="reset"], [type="submit"]), textarea, select) {\n    /* CSS here */\n}\n\n.foooooooooooooooooooo :not(input:not([type="button"], [type="reset"], [type="submit"]), textarea, select) {\n    /* CSS here */\n}\n'
        expected = ':where(\n  input:not([type="button"], [type="reset"], [type="submit"]),\n  textarea,\n  select\n) {\n  /* CSS here */\n}\n\n.foooooooooooooooooooo\n  :where(\n    input:not([type="button"], [type="reset"], [type="submit"]),\n    textarea,\n    select\n  ) {\n  /* CSS here */\n}\n\n:is(\n  input:not([type="button"], [type="reset"], [type="submit"]),\n  textarea,\n  select\n) {\n  /* CSS here */\n}\n\n.foooooooooooooooooooo\n  :is(\n    input:not([type="button"], [type="reset"], [type="submit"]),\n    textarea,\n    select\n  ) {\n  /* CSS here */\n}\n\n:not(\n  input:not([type="button"], [type="reset"], [type="submit"]),\n  textarea,\n  select\n) {\n  /* CSS here */\n}\n\n.foooooooooooooooooooo\n  :not(\n    input:not([type="button"], [type="reset"], [type="submit"]),\n    textarea,\n    select\n  ) {\n  /* CSS here */\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="indent.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_pseudo_call_css(self, prettier_binary):
        """Test: pseudo_call.css"""
        input_code = 'div:not(:last-child) {\n}\n'
        expected = 'div:not(:last-child) {\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="pseudo_call.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestQuotes:
    """Tests for quotes formatting."""

    def test_0000_quotes_css(self, prettier_binary):
        """Test: quotes.css"""
        input_code = '@charset "UTF-8";\n/* @charset must always have double quotes: https://www.w3.org/TR/css-syntax-3/#determine-the-fallback-encoding */\n/* Also, it has to be the very first thing in the file, but here are some more tests anyway: */\n@charset \'UTF-8\'; /* Single quotes are invalid here. Keep them since we don\'t know what the user is doing. */\n\n@supports (content: one "two" three \'four\') {\n  a[href="foo" y],\n  abbr[title^=\'It\\\'s a trap!\'],\n  img[src=""] {\n    /* Simple strings. */\n    content: "abc";\n    content: \'abc\';\n\n    /* Escape. */\n    content: \'\\A\';\n\n    /* Emoji. */\n    content: \'🐶\';\n\n    /* Empty string. */\n    content: "";\n    content: \'\';\n\n    /* Single double quote. */\n    content: "\\"";\n    content: \'"\';\n\n    /* Single single quote. */\n    content: "\'";\n    content: \'\\\'\';\n\n    /* One of each. */\n    content: "\\"\'";\n    content: \'"\\\'\';\n\n    /* One of each with unnecessary escapes. */\n    content: "\\"\\\'";\n    content: \'\\"\\\'\';\n\n    /* More double quotes than single quotes. */\n    content: "\\"\'\\"";\n    content: \'"\\\'"\';\n\n    /* More single quotes than double quotes. */\n    content: "\\"\'\'";\n    content: \'"\\\'\\\'\';\n\n    /* Two of each. */\n    content: "\\"\\"\'\'";\n    content: \'""\\\'\\\'\';\n\n    /* Single backslash. */\n    content: \'\\\\\';\n    content: "\\\\";\n\n    /* Backslases. */\n    content: "\\"\\\\\\"\\\\\\\\\\" \'\\\'\\\\\'\\\\\\\'\\\\\\\\\'";\n    content: \'\\\'\\\\\\\'\\\\\\\\\\\' "\\"\\\\"\\\\\\"\\\\\\\\"\';\n\n    /* Somewhat more real-word example. */\n    content: "He\'s sayin\': \\"How\'s it goin\'?\\" Don\'t ask me why.";\n    content: \'He\\\'s sayin\\\': "How\\\'s it goin\\\'?" Don\\\'t ask me why.\';\n\n    /* Somewhat more real-word example 2. */\n    content: "var backslash = \\"\\\\\\", doubleQuote = \'\\"\';";\n    content: \'var backslash = "\\\\", doubleQuote = \\\'"\\\';\';\n\n    /* Leave all "escapes" alone. */\n    content: "\\Abc4 foo \\n" /* "comment" */ "\\end";\n    content: \'\\Abc4 foo \\n\' /* \'comment\' */ \'\\end\';\n  }\n}\n\n@import "file.css";\n@import \'file.css\';\n\n@import url("foo.css");\n@import url(\'foo.css\');\n\n@import "foo.css" screen and (orientation: landscape);\n@import \'foo.css\' screen and (orientation: landscape);\n\n@foo "one";\n@foo \'one\';\n@foo "one" two \'three\';\n@foo ("one");\n@foo (\'one\');\n@foo ("one" two \'three\');\n\none "two" three {}\none \'two\' three {}\n'
        expected = '@charset "UTF-8";\n/* @charset must always have double quotes: https://www.w3.org/TR/css-syntax-3/#determine-the-fallback-encoding */\n/* Also, it has to be the very first thing in the file, but here are some more tests anyway: */\n@charset \'UTF-8\'; /* Single quotes are invalid here. Keep them since we don\'t know what the user is doing. */\n\n@supports (content: one \'two\' three \'four\') {\n  a[href=\'foo\' y],\n  abbr[title^="It\'s a trap!"],\n  img[src=\'\'] {\n    /* Simple strings. */\n    content: \'abc\';\n    content: \'abc\';\n\n    /* Escape. */\n    content: \'\\A\';\n\n    /* Emoji. */\n    content: \'🐶\';\n\n    /* Empty string. */\n    content: \'\';\n    content: \'\';\n\n    /* Single double quote. */\n    content: \'"\';\n    content: \'"\';\n\n    /* Single single quote. */\n    content: "\'";\n    content: "\'";\n\n    /* One of each. */\n    content: \'"\\\'\';\n    content: \'"\\\'\';\n\n    /* One of each with unnecessary escapes. */\n    content: \'"\\\'\';\n    content: \'\\"\\\'\';\n\n    /* More double quotes than single quotes. */\n    content: \'"\\\'"\';\n    content: \'"\\\'"\';\n\n    /* More single quotes than double quotes. */\n    content: "\\"\'\'";\n    content: "\\"\'\'";\n\n    /* Two of each. */\n    content: \'""\\\'\\\'\';\n    content: \'""\\\'\\\'\';\n\n    /* Single backslash. */\n    content: \'\\\\\';\n    content: \'\\\\\';\n\n    /* Backslases. */\n    content: "\\"\\\\\\"\\\\\\\\\\" \'\\\'\\\\\'\\\\\\\'\\\\\\\\\'";\n    content: \'\\\'\\\\\\\'\\\\\\\\\\\' "\\"\\\\"\\\\\\"\\\\\\\\"\';\n\n    /* Somewhat more real-word example. */\n    content: "He\'s sayin\': \\"How\'s it goin\'?\\" Don\'t ask me why.";\n    content: "He\'s sayin\': \\"How\'s it goin\'?\\" Don\'t ask me why.";\n\n    /* Somewhat more real-word example 2. */\n    content: \'var backslash = "\\\\", doubleQuote = \\\'"\\\';\';\n    content: \'var backslash = "\\\\", doubleQuote = \\\'"\\\';\';\n\n    /* Leave all "escapes" alone. */\n    content: \'\\Abc4 foo \\n\' /* "comment" */ \'\\end\';\n    content: \'\\Abc4 foo \\n\' /* \'comment\' */ \'\\end\';\n  }\n}\n\n@import \'file.css\';\n@import \'file.css\';\n\n@import url(\'foo.css\');\n@import url(\'foo.css\');\n\n@import \'foo.css\' screen and (orientation: landscape);\n@import \'foo.css\' screen and (orientation: landscape);\n\n@foo "one";\n@foo \'one\';\n@foo "one" two \'three\';\n@foo ("one");\n@foo (\'one\');\n@foo ("one" two \'three\');\n\none \'two\' three {\n}\none \'two\' three {\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="quotes.css", singleQuote=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestSelector_Call:
    """Tests for selector-call formatting."""

    def test_0000_call_css(self, prettier_binary):
        """Test: call.css"""
        input_code = '.e:extend(.f, .g) {}\n'
        expected = '.e:extend(.f, .g) {\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="call.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestSelector_String:
    """Tests for selector-string formatting."""

    def test_0000_string_css(self, prettier_binary):
        """Test: string.css"""
        input_code = ':not(".public/basics/positioning") {\n}\n'
        expected = ':not(".public/basics/positioning") {\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="string.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestTrailing_Comma:
    """Tests for trailing-comma formatting."""

    def test_0000_var_func_css(self, prettier_binary):
        """Test: var-func.css"""
        input_code = '.foo {\n\t--bar: var(--baz,);\n  --bar: var(--baz     ,);\n  --bar: var(--baz     ,    );\n  --bar: var(--baz,);\n\t--bar: var(   --baz1, --baz2    , );\n}\n'
        expected = '.foo {\n  --bar: var(--baz,);\n  --bar: var(--baz,);\n  --bar: var(--baz,);\n  --bar: var(--baz,);\n  --bar: var(--baz1, --baz2,);\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="var-func.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestUnits:
    """Tests for units formatting."""

    def test_0000_values_css(self, prettier_binary):
        """Test: values.css"""
        input_code = '@value 4XLarge 28/36px;\n\n.postCssLowerCasingValueName {\n  font: 4XLarge Helvetica;\n}\n\n.cssUnits {\n  a: 5EM;\n  a: 5REM;\n  a: 5EX;\n  a: 5REX;\n  a: 5CAP;\n  a: 5RCAP;\n  a: 5CH;\n  a: 5RCH;\n  a: 5IC;\n  a: 5RIC;\n  a: 5LH;\n  a: 5RLH;\n  a: 5VH;\n  a: 5VW;\n  a: 5VI;\n  a: 5VB;\n  a: 5VMIN;\n  a: 5VMAX;\n  a: 5CM;\n  a: 5MM;\n  a: 5q;\n  a: 5IN;\n  a: 5PT;\n  a: 5PC;\n  a: 5PX;\n  a: 5DEG;\n  a: 5GRAD;\n  a: 5RAD;\n  a: 5S;\n  a: 5MS;\n  a: 5hZ;\n  a: 5KhZ;\n  a: 5DPI;\n  a: 5DPCM;\n  a: 5DPPX;\n  a: 5X;\n\n  a: 5PROTOTYPE;\n  a: 5constructoR;\n}\n'
        expected = '@value 4XLarge 28/36px;\n\n.postCssLowerCasingValueName {\n  font: 4XLarge Helvetica;\n}\n\n.cssUnits {\n  a: 5em;\n  a: 5rem;\n  a: 5ex;\n  a: 5rex;\n  a: 5cap;\n  a: 5rcap;\n  a: 5ch;\n  a: 5rch;\n  a: 5ic;\n  a: 5ric;\n  a: 5lh;\n  a: 5rlh;\n  a: 5vh;\n  a: 5vw;\n  a: 5vi;\n  a: 5vb;\n  a: 5vmin;\n  a: 5vmax;\n  a: 5cm;\n  a: 5mm;\n  a: 5Q;\n  a: 5in;\n  a: 5pt;\n  a: 5pc;\n  a: 5px;\n  a: 5deg;\n  a: 5grad;\n  a: 5rad;\n  a: 5s;\n  a: 5ms;\n  a: 5Hz;\n  a: 5kHz;\n  a: 5dpi;\n  a: 5dpcm;\n  a: 5dppx;\n  a: 5x;\n\n  a: 5PROTOTYPE;\n  a: 5constructoR;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="values.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestUrl:
    """Tests for url formatting."""

    def test_0000_url_css(self, prettier_binary):
        """Test: url.css"""
        input_code = 'div {\n  background: url(/images/bg.png);\n  background: -fb-url(/images/bg.png);\n}\n\n@font-face {\n  src: url(RobotoFlex-VariableFont_GRAD,XTRA,YOPQ,YTAS,YTDE,YTFI,YTLC,YTUC,opsz,slnt,wdth,wght.ttf);\n  src: url(foo.ttf?query=foo,bar,);\n  src: url(foo.woff2?foo=rgb\\(255,255,0\\));\n}\n\na {\n  content: url(https://example.com/\\)\\).jpg);\n  content: url(https://example.com/\\(\\(.jpg);\n  content: url(https://example.com/\\ \\ .jpg);\n  content: url(   https://example.com/\\)\\).jpg   );\n  content: url(   https://example.com/\\(\\(.jpg   );\n  content: url(   https://example.com/\\ \\ .jpg   );\n\n  background:\n    no-repeat url(https://example.com/\\)\\).jpg),\n    no-repeat url(https://example.com/\\(\\(.jpg),\n    no-repeat url(https://example.com/\\ \\ .jpg),\n    no-repeat url(   https://example.com/\\)\\).jpg   ),\n    no-repeat url(   https://example.com/\\(\\(.jpg   ),\n    no-repeat url(   https://example.com/\\ \\ .jpg   ),\n    no-repeat url(foo.ttf?query=foo,bar,),\n    no-repeat url(foo.woff2?foo=rgb\\(255,255,0\\))\n    no-repeat url(RobotoFlex-VariableFont_GRAD,XTRA,YOPQ,YTAS,YTDE,YTFI,YTLC,YTUC,opsz,slnt,wdth,wght.ttf);\n  ;\n}\n'
        expected = 'div {\n  background: url(/images/bg.png);\n  background: -fb-url(/images/bg.png);\n}\n\n@font-face {\n  src: url(RobotoFlex-VariableFont_GRAD,XTRA,YOPQ,YTAS,YTDE,YTFI,YTLC,YTUC,opsz,slnt,wdth,wght.ttf);\n  src: url(foo.ttf?query=foo,bar,);\n  src: url(foo.woff2?foo=rgb\\(255,255,0\\));\n}\n\na {\n  content: url(https://example.com/\\)\\).jpg);\n  content: url(https://example.com/\\(\\(.jpg);\n  content: url(https://example.com/\\ \\ .jpg);\n  content: url(   https://example.com/\\)\\).jpg   );\n  content: url(   https://example.com/\\(\\(.jpg   );\n  content: url(https://example.com/\\ \\ .jpg);\n\n  background: no-repeat url(https://example.com/\\)\\).jpg),\n    no-repeat url(https://example.com/\\(\\(.jpg),\n    no-repeat url(https://example.com/\\ \\ .jpg),\n    no-repeat url(   https://example.com/\\)\\).jpg   ),\n    no-repeat url(   https://example.com/\\(\\(.jpg   ),\n    no-repeat url(   https://example.com/\\ \\ .jpg   ),\n    no-repeat url(foo.ttf?query=foo,bar,),\n    no-repeat url(foo.woff2?foo=rgb\\(255,255,0\\))\n    no-repeat url(RobotoFlex-VariableFont_GRAD,XTRA,YOPQ,YTAS,YTDE,YTFI,YTLC,YTUC,opsz,slnt,wdth,wght.ttf);\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="url.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestVariables:
    """Tests for variables formatting."""

    def test_0000_variables_css(self, prettier_binary):
        """Test: variables.css"""
        input_code = '.foo {\n    --prop: 10px;\n    prop1: var(--prop);\n    prop2: var(--my-var, --my-background, pink);\n    prop3: calc(var(--prop) * 1px);\n}\n\n@supports (--foo: green) {\n    body {\n        color: var(--varName);\n    }\n}\n'
        expected = '.foo {\n  --prop: 10px;\n  prop1: var(--prop);\n  prop2: var(--my-var, --my-background, pink);\n  prop3: calc(var(--prop) * 1px);\n}\n\n@supports (--foo: green) {\n  body {\n    color: var(--varName);\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="variables.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestYaml:
    """Tests for yaml formatting."""

    def test_0000_comment_after_css(self, prettier_binary):
        """Test: comment_after.css"""
        input_code = '---\ntitle: Title\ndescription: Description\n---\n/* comment */\n.something {\n}\n'
        expected = '---\ntitle: Title\ndescription: Description\n---\n\n/* comment */\n.something {\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="comment_after.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_empty_css(self, prettier_binary):
        """Test: empty.css"""
        input_code = '---\n---\n\na {\n    color: red;\n}\n'
        expected = '---\n---\n\na {\n  color: red;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="empty.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_ignore_css(self, prettier_binary):
        """Test: ignore.css"""
        input_code = '---\nhello: world\n---\n\n/* prettier-ignore */\n.foo {}\n'
        expected = '---\nhello: world\n---\n\n/* prettier-ignore */\n.foo {}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="ignore.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0003_malformed_2_css(self, prettier_binary):
        """Test: malformed-2.css"""
        input_code = '---\nfoo: bar\n---\n\na {\ncolor:blue\n}\n\n---\n\n.b {\ncolor:red\n}'
        expected = '---\nfoo: bar\n---\n\na {\n  color: blue;\n}\n\n--- .b {\n  color: red;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="malformed-2.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0004_with_comments_css(self, prettier_binary):
        """Test: with_comments.css"""
        input_code = '---\ntitle: Title\ndescription: Description\n# This is a comment\n---\n\na {\n    color: red;\n}'
        expected = '---\ntitle: Title\ndescription: Description\n# This is a comment\n---\n\na {\n  color: red;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="with_comments.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0005_yaml_css(self, prettier_binary):
        """Test: yaml.css"""
        input_code = '---\ntitle: Title\ndescription: Description\n---\n\na {\n    color: red;\n}\n'
        expected = '---\ntitle: Title\ndescription: Description\n---\n\na {\n  color: red;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="css",
            print_width=80, stdin_file_path="yaml.css"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

