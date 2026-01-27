"""
Integration tests for Prettier typescript formatting.

Auto-generated from Prettier snapshot tests.
Total: 50 tests
"""

import subprocess
import pytest


class TestAngular_Component_Examples:
    """Tests for angular-component-examples formatting."""

    def test_0000_test_15934_computed_component_ts(self, prettier_binary):
        """Test: 15934-computed.component.ts"""
        input_code = 'import { Component } from \'@angular/core\';\n\nconst styles = "foobar";\n\n@Component({\n    selector: \'app-root\',\n    template: `\n        <h1>My App</h1>\n        <app-todo-list></app-todo-list>\n    `,\n    [styles]: `h1 { color: blue }`\n})\nexport class AppComponent {}\n'
        expected = 'import { Component } from "@angular/core";\n\nconst styles = "foobar";\n\n@Component({\n  selector: "app-root",\n  template: `\n    <h1>My App</h1>\n    <app-todo-list></app-todo-list>\n  `,\n  [styles]: `h1 { color: blue }`,\n})\nexport class AppComponent {}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="15934-computed.component.ts", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestArgument_Expansion:
    """Tests for argument-expansion formatting."""

    def test_0000_arrow_with_return_type_ts(self, prettier_binary):
        """Test: arrow-with-return-type.ts"""
        input_code = 'longfunctionWithCall1("bla", foo, (thing: string): complex<type<something>> => {\n  code();\n});\n\nlongfunctionWithCall12("bla", foo, (thing: string): complex<type<something>> => {\n  code();\n});\n\nlongfunctionWithCallBack("blabla", foobarbazblablablablabla, (thing: string): complex<type<something>> => {\n  code();\n});\n\nlongfunctionWithCallBack("blabla", foobarbazblablabla, (thing: string): complex<type<something>> => {\n  code();\n});\n\nlongfunctionWithCall1("bla", foo, (thing: string): complex<type<`\n`>> => {\n  code();\n});\n'
        expected = 'longfunctionWithCall1("bla", foo, (thing: string): complex<type<something>> => {\n  code();\n});\n\nlongfunctionWithCall12(\n  "bla",\n  foo,\n  (thing: string): complex<type<something>> => {\n    code();\n  },\n);\n\nlongfunctionWithCallBack(\n  "blabla",\n  foobarbazblablablablabla,\n  (thing: string): complex<type<something>> => {\n    code();\n  },\n);\n\nlongfunctionWithCallBack(\n  "blabla",\n  foobarbazblablabla,\n  (thing: string): complex<type<something>> => {\n    code();\n  },\n);\n\nlongfunctionWithCall1(\n  "bla",\n  foo,\n  (\n    thing: string,\n  ): complex<\n    type<`\n`>\n  > => {\n    code();\n  },\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="arrow-with-return-type.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestArrow_Comments:
    """Tests for arrow_comments formatting."""

    def test_0000_issue_11100_ts(self, prettier_binary):
        """Test: issue-11100.ts"""
        input_code = 'const fn3 = (): any => /*\nMultiple line\n*/\nnull;\n\nconst fn4 = (): any => /* single line */\nnull;\n\nconst fn5 = (): any /* single line */ =>\nnull;\n\nconst fn6 = (): any => // line comment\nnull;\n\nconst fn7 = (a) => /*\nMultiple line\n*/\nnull;\n\nconst fn8 = () => /*\nMultiple line\n*/\nnull;\n'
        expected = 'const fn3 = (): any =>\n  /*\nMultiple line\n*/\n  null;\n\nconst fn4 = (): any => /* single line */ null;\n\nconst fn5 = (): any /* single line */ => null;\n\nconst fn6 = (): any =>\n  // line comment\n  null;\n\nconst fn7 = (\n  a /*\nMultiple line\n*/,\n) => null;\n\nconst fn8 = () =>\n  /*\nMultiple line\n*/\n  null;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="issue-11100.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestArrows:
    """Tests for arrows formatting."""

    def test_0000_arrow_function_expression_ts(self, prettier_binary):
        """Test: arrow_function_expression.ts"""
        input_code = 'a = (b?) => c;\n'
        expected = 'a = (b?) => c;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="arrow_function_expression.ts", arrowParens="always"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestAs:
    """Tests for as formatting."""

    def test_0000_export_default_as_ts(self, prettier_binary):
        """Test: export_default_as.ts"""
        input_code = 'export default (function log() {} as typeof console.log)\n'
        expected = 'export default (function log() {} as typeof console.log);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="export_default_as.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestAssert:
    """Tests for assert formatting."""

    def test_0000_index_ts(self, prettier_binary):
        """Test: index.ts"""
        input_code = "const assertString = (x: any): asserts x => {\n  console.assert(typeof x === 'string');\n}\n\nfunction assertsString(x: any): asserts x {\n  console.assert(typeof x === 'string');\n}\n\nconst assertStringWithGuard = (x: any): asserts x is string => {\n  console.assert(typeof x === 'string');\n}\n\nfunction assertsStringWithGuard(x: any): asserts x is string {\n  console.assert(typeof x === 'string');\n}\n\ninterface AssertFoo {\n  isString(node: any): asserts node;\n}\n\nclass AssertsFoo {\n  isBar(): asserts this {\n    return;\n  }\n  isBaz = (): asserts this => {\n    return;\n  }\n}"
        expected = 'const assertString = (x: any): asserts x => {\n  console.assert(typeof x === "string");\n};\n\nfunction assertsString(x: any): asserts x {\n  console.assert(typeof x === "string");\n}\n\nconst assertStringWithGuard = (x: any): asserts x is string => {\n  console.assert(typeof x === "string");\n};\n\nfunction assertsStringWithGuard(x: any): asserts x is string {\n  console.assert(typeof x === "string");\n}\n\ninterface AssertFoo {\n  isString(node: any): asserts node;\n}\n\nclass AssertsFoo {\n  isBar(): asserts this {\n    return;\n  }\n  isBaz = (): asserts this => {\n    return;\n  };\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="index.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestAssignment:
    """Tests for assignment formatting."""

    def test_0000_issue_8619_ts(self, prettier_binary):
        """Test: issue-8619.ts"""
        input_code = '{\n    {\n        {\n            const myLongVariableName: MyLongTypeName | null = myLongFunctionCallHere();\n        }\n    }\n}\n'
        expected = '{\n  {\n    {\n      const myLongVariableName: MyLongTypeName | null =\n        myLongFunctionCallHere();\n    }\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="issue-8619.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestCast:
    """Tests for cast formatting."""

    def test_0000_generic_cast_ts(self, prettier_binary):
        """Test: generic-cast.ts"""
        input_code = '// https://github.com/prettier/prettier/issues/4171\nfunction y() {\n\n  const fits = <Immutable.Map<string, any>>fits();\n  const fitsObjLiteral = <Immutable.Map<string, any>>{ a: "test" };\n  const fitsArrayLiteral = <Immutable.Map<string, any>>["test", "test2"]\n\n  const breakAfterCast = <Immutable.Map<string, any>>someExistingConfigMap.mergeDeep(fallbackOpts);\n\n  const stillTooLong = <Immutable.Map<string, boolean, number, object, null, undefined, any, void, never>>someExistingConfigMap.mergeDeep(fallbackOptions);\n\n  const stillTooLong2 = <Immutable.Map<string, boolean, number, object, null, undefined, any, void, never> | undefined>someExistingConfigMap.mergeDeep(fallbackOptions);\n\n  const stillTooLong3 = <Immutable.Map<string>>someExistingConfigMap.mergeDeep(fallbackOptions.someMethodWithLongName(param1, param2));\n\n  const stillTooLong4 = <Immutable.Map<string, boolean, number, object, null, undefined, any, void, never> | undefined>someExistingConfigMap.mergeDeep(fallbackOptions.someMethodWithLongName(param1, param2));\n  \n  const testObjLiteral = <Immutable.Map<string, any>>{ property1: "myPropertyVal" };\n\n  const testObjLiteral2 = <Immutable.Map<string, any, number, boolean, object, null, undefined, never, "extra long">>{ property1: "myPropertyVal" };\n\n  const testArrayLiteral = <Immutable.Map<string, any>>["first", "second", "third"];\n\n  const testArrayLiteral2 = <Immutable.Map<string, any, number, boolean, object, null, undefined, never, "extra long">>["first", "second", "third"];\n\n  const insideFuncCall = myFunc(param1, <Immutable.Map<string, any>>param2, param3)\n}\n\n// https://github.com/prettier/prettier/issues/4168\nfunction x() {\n  const fits = <PermissionsChecker<any> | undefined>(<any>permissions)[type];\n  const fitsObjLiteral = <PermissionsChecker<any> | undefined>{ a: "test" };\n  const fitsArrayLiteral = <PermissionsChecker<any> | undefined>["t1", "t2"];\n\n  const breakAfterCast = <PermissionsChecker<any> | undefined>(<any>permissions)[receiverType];\n\n  const stillTooLong = <PermissionsChecker<object> | undefined | number | string | boolean>(<any>permissions)[receiverType];\n\n  const stillTooLong2 = <PermissionsChecker<object> | undefined | number | string | boolean | null | never>(<any>permissions)[receiverType];\n\n  const stillTooLong3 = <PermissionsChecker<object> | undefined>(<any>permissions.someMethodWithLongName(parameter1, parameter2))[receiverTypeLongName];\n\n  const stillTooLong4 = <PermissionsChecker<object> | undefined | number | string | boolean | null | never>(<any>permissions.someMethodWithLongName(parameter1, parameter2))[receiverTypeLongName];\n\n  const testObjLiteral =  <PermissionsChecker<any> | undefined>{ prop1: "myPropVal" };\n\n  const testObjLiteral2 = <PermissionsChecker<object> | undefined | number | string | boolean | null | never | object>{ prop1: "myPropVal" };\n\n  const testArrayLiteral = <PermissionsChecker<any> | undefined>["first", "second", "third"];\n\n  const testArrayLiteral2 = <PermissionsChecker<object> | undefined | number | string | boolean | null | never | object>["first", "second", "third"];\n\n  const insideFuncCall = myFunc(param1, <PermissionsChecker<any> | undefined>param2, param3)\n}\n'
        expected = '// https://github.com/prettier/prettier/issues/4171\nfunction y() {\n  const fits = <Immutable.Map<string, any>>fits();\n  const fitsObjLiteral = <Immutable.Map<string, any>>{ a: "test" };\n  const fitsArrayLiteral = <Immutable.Map<string, any>>["test", "test2"];\n\n  const breakAfterCast = <Immutable.Map<string, any>>(\n    someExistingConfigMap.mergeDeep(fallbackOpts)\n  );\n\n  const stillTooLong = <\n    Immutable.Map<\n      string,\n      boolean,\n      number,\n      object,\n      null,\n      undefined,\n      any,\n      void,\n      never\n    >\n  >someExistingConfigMap.mergeDeep(fallbackOptions);\n\n  const stillTooLong2 = <\n    | Immutable.Map<\n        string,\n        boolean,\n        number,\n        object,\n        null,\n        undefined,\n        any,\n        void,\n        never\n      >\n    | undefined\n  >someExistingConfigMap.mergeDeep(fallbackOptions);\n\n  const stillTooLong3 = <Immutable.Map<string>>(\n    someExistingConfigMap.mergeDeep(\n      fallbackOptions.someMethodWithLongName(param1, param2),\n    )\n  );\n\n  const stillTooLong4 = <\n    | Immutable.Map<\n        string,\n        boolean,\n        number,\n        object,\n        null,\n        undefined,\n        any,\n        void,\n        never\n      >\n    | undefined\n  >someExistingConfigMap.mergeDeep(\n    fallbackOptions.someMethodWithLongName(param1, param2),\n  );\n\n  const testObjLiteral = <Immutable.Map<string, any>>{\n    property1: "myPropertyVal",\n  };\n\n  const testObjLiteral2 = <\n    Immutable.Map<\n      string,\n      any,\n      number,\n      boolean,\n      object,\n      null,\n      undefined,\n      never,\n      "extra long"\n    >\n  >{ property1: "myPropertyVal" };\n\n  const testArrayLiteral = <Immutable.Map<string, any>>[\n    "first",\n    "second",\n    "third",\n  ];\n\n  const testArrayLiteral2 = <\n    Immutable.Map<\n      string,\n      any,\n      number,\n      boolean,\n      object,\n      null,\n      undefined,\n      never,\n      "extra long"\n    >\n  >["first", "second", "third"];\n\n  const insideFuncCall = myFunc(\n    param1,\n    <Immutable.Map<string, any>>param2,\n    param3,\n  );\n}\n\n// https://github.com/prettier/prettier/issues/4168\nfunction x() {\n  const fits = <PermissionsChecker<any> | undefined>(<any>permissions)[type];\n  const fitsObjLiteral = <PermissionsChecker<any> | undefined>{ a: "test" };\n  const fitsArrayLiteral = <PermissionsChecker<any> | undefined>["t1", "t2"];\n\n  const breakAfterCast = <PermissionsChecker<any> | undefined>(\n    (<any>permissions)[receiverType]\n  );\n\n  const stillTooLong = <\n    PermissionsChecker<object> | undefined | number | string | boolean\n  >(<any>permissions)[receiverType];\n\n  const stillTooLong2 = <\n    | PermissionsChecker<object>\n    | undefined\n    | number\n    | string\n    | boolean\n    | null\n    | never\n  >(<any>permissions)[receiverType];\n\n  const stillTooLong3 = <PermissionsChecker<object> | undefined>(\n    (<any>permissions.someMethodWithLongName(parameter1, parameter2))[\n      receiverTypeLongName\n    ]\n  );\n\n  const stillTooLong4 = <\n    | PermissionsChecker<object>\n    | undefined\n    | number\n    | string\n    | boolean\n    | null\n    | never\n  >(<any>permissions.someMethodWithLongName(parameter1, parameter2))[\n    receiverTypeLongName\n  ];\n\n  const testObjLiteral = <PermissionsChecker<any> | undefined>{\n    prop1: "myPropVal",\n  };\n\n  const testObjLiteral2 = <\n    | PermissionsChecker<object>\n    | undefined\n    | number\n    | string\n    | boolean\n    | null\n    | never\n    | object\n  >{ prop1: "myPropVal" };\n\n  const testArrayLiteral = <PermissionsChecker<any> | undefined>[\n    "first",\n    "second",\n    "third",\n  ];\n\n  const testArrayLiteral2 = <\n    | PermissionsChecker<object>\n    | undefined\n    | number\n    | string\n    | boolean\n    | null\n    | never\n    | object\n  >["first", "second", "third"];\n\n  const insideFuncCall = myFunc(\n    param1,\n    <PermissionsChecker<any> | undefined>param2,\n    param3,\n  );\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="generic-cast.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestClass:
    """Tests for class formatting."""

    def test_0000_optional_ts(self, prettier_binary):
        """Test: optional.ts"""
        input_code = 'class X {\n  private foo? = undefined;\n  "a-prop"?: boolean;\n}\n\nclass A {\n  protected [s]?() {}\n}\n'
        expected = 'class X {\n  private foo? = undefined;\n  "a-prop"?: boolean;\n}\n\nclass A {\n  protected [s]?() {}\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="optional.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestClass_And_Interface_Heritage_Break:
    """Tests for class-and-interface_heritage-break formatting."""

    def test_0000_member_expression_like_ts(self, prettier_binary):
        """Test: member-expression-like.ts"""
        input_code = 'class A_long_long_long_long_long_long_long_long_name1\n  extends eslint.Rule.RuleModule {}\n\nclass Short\n  extends eslint.Rule.RuleModule {}\n\nclass A_long_long_long_long_long_long_long_long_name12\n  extends eslint.Rule?.RuleModule {}\n\ninterface A_long_long_long_long_long_long_long_long_name2\n  extends eslint.Rule.RuleModule {}\n\nclass A_long_long_long_long_long_long_long_long_name2\n  implements eslint.Rule.RuleModule {}\n\nclass A_long_long_long_long_long_long_long_long_name3\n  extends eslint.Rule.RuleModule\n  implements eslint.Rule.RuleModule {}\n'
        expected = 'class A_long_long_long_long_long_long_long_long_name1\n  extends eslint.Rule.RuleModule {}\n\nclass Short extends eslint.Rule.RuleModule {}\n\nclass A_long_long_long_long_long_long_long_long_name12\n  extends eslint.Rule?.RuleModule {}\n\ninterface A_long_long_long_long_long_long_long_long_name2\n  extends eslint.Rule.RuleModule {}\n\nclass A_long_long_long_long_long_long_long_long_name2\n  implements eslint.Rule.RuleModule {}\n\nclass A_long_long_long_long_long_long_long_long_name3\n  extends eslint.Rule.RuleModule\n  implements eslint.Rule.RuleModule {}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="member-expression-like.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestComments:
    """Tests for comments formatting."""

    def test_0000_test_15707_ts(self, prettier_binary):
        """Test: 15707.ts"""
        input_code = 'const {\n  foo,\n  // bar\n  // baz\n}: Foo = expr;\n\nconst {\n  foo1,\n  // bar\n  foo2,\n  // baz\n}: Foo = expr;\n\nconst [\n  foo,\n  // bar\n  // baz\n]: Foo = expr;\n\nconst [\n  foo1,\n  // bar\n  foo2,\n  // baz\n]: Foo = expr;\n\nfunction method({\n  foo,\n  // bar = "bar",\n  // bazz = "bazz",\n}: Foo) {}\n\nfunction method({\n  foo1,\n  // bar = "bar",\n  foo2\n  // bazz = "bazz",\n}: Foo) {}\n\nfunction method([\n  foo,\n  // bar = "bar",\n  foo2\n  // bazz = "bazz",\n]: Foo) {}\n\nconst {\n  // bar\n  // baz\n}: Foo = expr;\n\nconst [\n  // bar\n  // baz\n]: Foo = expr;\n'
        expected = 'const {\n  foo,\n  // bar\n  // baz\n}: Foo = expr;\n\nconst {\n  foo1,\n  // bar\n  foo2,\n  // baz\n}: Foo = expr;\n\nconst [\n  foo,\n  // bar\n  // baz\n]: Foo = expr;\n\nconst [\n  foo1,\n  // bar\n  foo2,\n  // baz\n]: Foo = expr;\n\nfunction method({\n  foo,\n  // bar = "bar",\n  // bazz = "bazz",\n}: Foo) {}\n\nfunction method({\n  foo1,\n  // bar = "bar",\n  foo2,\n  // bazz = "bazz",\n}: Foo) {}\n\nfunction method([\n  foo,\n  // bar = "bar",\n  foo2,\n  // bazz = "bazz",\n]: Foo) {}\n\nconst {\n  // bar\n  // baz\n}: Foo = expr;\n\nconst [\n  // bar\n  // baz\n]: Foo = expr;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="15707.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_location_ts(self, prettier_binary):
        """Test: location.ts"""
        input_code = "function x({\n  x,\n  y,\n}: {\n  // Hello world.\n  x: string,\n  // Yoyo.\n  y: string,\n}) {}\n\nexport interface ApplicationEventData {\n  registerBroadcastReceiver(onReceiveCallback: (\n    context: any /* android.content.Context */,\n    intent: any /* android.content.Intent */\n  ) => void): void;\n}\n\nexport type WrappedFormUtils = {\n  getFieldDecorator(id: string, options?: {\n    /** 子节点的值的属性，如 Checkbox 的是 'checked' */\n    valuePropName?: string;\n    /** 子节点的初始值，类型、可选值均由子节点决定 */\n    initialValue?: any;\n    /** 收集子节点的值的时机 */\n    trigger?: string;\n    /** 可以把 onChange 的参数转化为控件的值，例如 DatePicker 可设为：(date, dateString) => dateString */\n    getValueFromEvent?: (...args: any[]) => any;\n    /** 校验子节点值的时机 */\n    validateTrigger?: string | string[];\n    /** 校验规则，参见 [async-validator](https://github.com/yiminghe/async-validator) */\n    rules?: ValidationRule[];\n    /** 是否和其他控件互斥，特别用于 Radio 单选控件 */\n    exclusive?: boolean;\n  }): (node: React.ReactNode) => React.ReactNode;\n};\n"
        expected = "function x({\n  x,\n  y,\n}: {\n  // Hello world.\n  x: string;\n  // Yoyo.\n  y: string;\n}) {}\n\nexport interface ApplicationEventData {\n  registerBroadcastReceiver(\n    onReceiveCallback: (\n      context: any /* android.content.Context */,\n      intent: any /* android.content.Intent */,\n    ) => void,\n  ): void;\n}\n\nexport type WrappedFormUtils = {\n  getFieldDecorator(\n    id: string,\n    options?: {\n      /** 子节点的值的属性，如 Checkbox 的是 'checked' */\n      valuePropName?: string;\n      /** 子节点的初始值，类型、可选值均由子节点决定 */\n      initialValue?: any;\n      /** 收集子节点的值的时机 */\n      trigger?: string;\n      /** 可以把 onChange 的参数转化为控件的值，例如 DatePicker 可设为：(date, dateString) => dateString */\n      getValueFromEvent?: (...args: any[]) => any;\n      /** 校验子节点值的时机 */\n      validateTrigger?: string | string[];\n      /** 校验规则，参见 [async-validator](https://github.com/yiminghe/async-validator) */\n      rules?: ValidationRule[];\n      /** 是否和其他控件互斥，特别用于 Radio 单选控件 */\n      exclusive?: boolean;\n    },\n  ): (node: React.ReactNode) => React.ReactNode;\n};\n"

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="location.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestCompiler:
    """Tests for compiler formatting."""

    def test_0000_checkInfiniteExpansionTermination_ts(self, prettier_binary):
        """Test: checkInfiniteExpansionTermination.ts"""
        input_code = '// Regression test for #1002\n// Before fix this code would cause infinite loop\n\ninterface IObservable<T> {\n    n: IObservable<T[]>; // Needed, must be T[]\n}\n\n// Needed\ninterface ISubject<T> extends IObservable<T> { }\n\ninterface Foo { x }\ninterface Bar { y }\n\nvar values: IObservable<Foo>;\nvar values2: ISubject<Bar>;\nvalues = values2;\n'
        expected = '// Regression test for #1002\n// Before fix this code would cause infinite loop\n\ninterface IObservable<T> {\n  n: IObservable<T[]>; // Needed, must be T[]\n}\n\n// Needed\ninterface ISubject<T> extends IObservable<T> {}\n\ninterface Foo {\n  x;\n}\ninterface Bar {\n  y;\n}\n\nvar values: IObservable<Foo>;\nvar values2: ISubject<Bar>;\nvalues = values2;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="checkInfiniteExpansionTermination.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestConditional_Types:
    """Tests for conditional-types formatting."""

    def test_0000_nested_in_condition_ts(self, prettier_binary):
        """Test: nested-in-condition.ts"""
        input_code = 'type Foo =\n  (ThingamabobberFactory extends AbstractThingamabobberFactory ? GobbledygookProvider : CompositeGobbledygookProvider) extends\n  DoubleGobbledygookProvider\n    ? UniqueDalgametreService\n    : CompositeZamazingoResolver;\n\ntype Foo2 =\n  DoubleGobbledygookProvider extends\n  (ThingamabobberFactory extends AbstractThingamabobberFactory ? GobbledygookProvider : CompositeGobbledygookProvider)\n    ? UniqueDalgametreService\n    : CompositeZamazingoResolver;\n\ntype Foo3 =\n  (ThingamabobberFactory extends AbstractThingamabobberFactory ? GobbledygookProvider : CompositeGobbledygookProvider) extends\n  (DoubleGobbledygookProvider extends MockGobbledygookProvider ? MockThingamabobberFactory : ThingamabobberFactory)\n    ? UniqueDalgametreService\n    : CompositeZamazingoResolver;\n'
        expected = 'type Foo =\n  (\n    ThingamabobberFactory extends AbstractThingamabobberFactory ?\n      GobbledygookProvider\n    : CompositeGobbledygookProvider\n  ) extends DoubleGobbledygookProvider ?\n    UniqueDalgametreService\n  : CompositeZamazingoResolver;\n\ntype Foo2 =\n  DoubleGobbledygookProvider extends (\n    ThingamabobberFactory extends AbstractThingamabobberFactory ?\n      GobbledygookProvider\n    : CompositeGobbledygookProvider\n  ) ?\n    UniqueDalgametreService\n  : CompositeZamazingoResolver;\n\ntype Foo3 =\n  (\n    ThingamabobberFactory extends AbstractThingamabobberFactory ?\n      GobbledygookProvider\n    : CompositeGobbledygookProvider\n  ) extends (\n    DoubleGobbledygookProvider extends MockGobbledygookProvider ?\n      MockThingamabobberFactory\n    : ThingamabobberFactory\n  ) ?\n    UniqueDalgametreService\n  : CompositeZamazingoResolver;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="nested-in-condition.ts", experimentalTernaries=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestConformance_Classes_Classdeclarations_Classabstractkeyword:
    """Tests for conformance_classes_classDeclarations_classAbstractKeyword formatting."""

    def test_0000_classAbstractAssignabilityConstructorFunction_ts(self, prettier_binary):
        """Test: classAbstractAssignabilityConstructorFunction.ts"""
        input_code = 'abstract class A { }\n\nvar AAA: new() => A;\n\nAAA = A;\nAAA = "asdf";'
        expected = 'abstract class A {}\n\nvar AAA: new () => A;\n\nAAA = A;\nAAA = "asdf";\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="classAbstractAssignabilityConstructorFunction.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestConformance_Classes_Constructordeclarations_Constructorparameters:
    """Tests for conformance_classes_constructorDeclarations_constructorParameters formatting."""

    def test_0000_constructorOverloadsWithOptionalParameters_ts(self, prettier_binary):
        """Test: constructorOverloadsWithOptionalParameters.ts"""
        input_code = 'class C {\n    foo: string;\n    constructor(x?, y?: any[]); \n    constructor() {\n    }\n}\n\nclass D<T> {\n    foo: string;\n    constructor(x?, y?: any[]); \n    constructor() {\n    }\n}'
        expected = 'class C {\n  foo: string;\n  constructor(x?, y?: any[]);\n  constructor() {}\n}\n\nclass D<T> {\n  foo: string;\n  constructor(x?, y?: any[]);\n  constructor() {}\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="constructorOverloadsWithOptionalParameters.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestConformance_Types_Any:
    """Tests for conformance_types_any formatting."""

    def test_0000_anyAsFunctionCall_ts(self, prettier_binary):
        """Test: anyAsFunctionCall.ts"""
        input_code = "// any is considered an untyped function call\n// can be called except with type arguments which is an error\n\nvar x: any;\nvar a = x();\nvar b = x('hello');\nvar c = x(x);\n"
        expected = '// any is considered an untyped function call\n// can be called except with type arguments which is an error\n\nvar x: any;\nvar a = x();\nvar b = x("hello");\nvar c = x(x);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="anyAsFunctionCall.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestConformance_Types_Functions:
    """Tests for conformance_types_functions formatting."""

    def test_0000_functionImplementations_ts(self, prettier_binary):
        """Test: functionImplementations.ts"""
        input_code = "// @allowUnreachableCode: true\n\n// FunctionExpression with no return type annotation and no return statement returns void\nvar v: void = function () { } ();\n\n// FunctionExpression f with no return type annotation and directly references f in its body returns any\nvar a: any = function f() {\n    return f;\n};\nvar a: any = function f() {\n    return f();\n};\n\n// FunctionExpression f with no return type annotation and indirectly references f in its body returns any\nvar a: any = function f() {\n    var x = f;\n    return x;\n};\n\n// Two mutually recursive function implementations with no return type annotations\nfunction rec1() {\n    return rec2();\n}\nfunction rec2() {\n    return rec1();\n}\nvar a = rec1();\nvar a = rec2();\n\n// Two mutually recursive function implementations with return type annotation in one\nfunction rec3(): number {\n    return rec4();\n}\nfunction rec4() {\n    return rec3();\n}\nvar n: number;\nvar n = rec3();\nvar n = rec4();\n\n// FunctionExpression with no return type annotation and returns a number\nvar n = function () {\n    return 3;\n} ();\n\n// FunctionExpression with no return type annotation and returns null\nvar nu = null;\nvar nu = function () {\n    return null;\n} ();\n\n// FunctionExpression with no return type annotation and returns undefined\nvar un = undefined;\nvar un = function () {\n    return undefined;\n} ();\n\n// FunctionExpression with no return type annotation and returns a type parameter type\nvar n = function <T>(x: T) {\n    return x;\n} (4);\n\n// FunctionExpression with no return type annotation and returns a constrained type parameter type\nvar n = function <T extends {}>(x: T) {\n    return x;\n} (4);\n\n// FunctionExpression with no return type annotation with multiple return statements with identical types\nvar n = function () {\n    return 3;\n    return 5;\n}();\n\n// Otherwise, the inferred return type is the first of the types of the return statement expressions\n// in the function body that is a supertype of each of the others, \n// ignoring return statements with no expressions.\n// A compile - time error occurs if no return statement expression has a type that is a supertype of each of the others.\n// FunctionExpression with no return type annotation with multiple return statements with subtype relation between returns\nclass Base { private m; }\nclass Derived extends Base { private q; }\nvar b: Base;\nvar b = function () {\n    return new Base(); return new Derived();\n} ();\n\n// FunctionExpression with no return type annotation with multiple return statements with one a recursive call\nvar a = function f() {\n    return new Base(); return new Derived(); return f(); // ?\n} ();\n\n// FunctionExpression with non -void return type annotation with a single throw statement\nundefined === function (): number {\n    throw undefined;\n};\n\n// Type of 'this' in function implementation is 'any'\nfunction thisFunc() {\n    var x = this;\n    var x: any;\n}\n\n// Function signature with optional parameter, no type annotation and initializer has initializer's type\nfunction opt1(n = 4) {\n    var m = n;\n    var m: number;\n}\n\n// Function signature with optional parameter, no type annotation and initializer has initializer's widened type\nfunction opt2(n = { x: null, y: undefined }) {\n    var m = n;\n    var m: { x: any; y: any };\n}\n\n// Function signature with initializer referencing other parameter to the left\nfunction opt3(n: number, m = n) {\n    var y = m;\n    var y: number;\n}\n\n// Function signature with optional parameter has correct codegen \n// (tested above)\n\n// FunctionExpression with non -void return type annotation return with no expression\nfunction f6(): number {\n    return;\n}\n\nclass Derived2 extends Base { private r: string; }\nclass AnotherClass { private x }\n// if f is a contextually typed function expression, the inferred return type is the union type\n// of the types of the return statement expressions in the function body, \n// ignoring return statements with no expressions.\nvar f7: (x: number) => string | number = x => { // should be (x: number) => number | string\n    if (x < 0) { return x; }\n    return x.toString();\n}\nvar f8: (x: number) => any = x => { // should be (x: number) => Base\n    return new Base();\n    return new Derived2();\n}\nvar f9: (x: number) => any = x => { // should be (x: number) => Base\n    return new Base();\n    return new Derived();\n    return new Derived2();\n}\nvar f10: (x: number) => any = x => { // should be (x: number) => Derived | Derived1\n    return new Derived();\n    return new Derived2();\n}\nvar f11: (x: number) => any = x => { // should be (x: number) => Base | AnotherClass\n    return new Base();\n    return new AnotherClass();\n}\nvar f12: (x: number) => any = x => { // should be (x: number) => Base | AnotherClass\n    return new Base();\n    return; // should be ignored\n    return new AnotherClass();\n}\n"
        expected = "// @allowUnreachableCode: true\n\n// FunctionExpression with no return type annotation and no return statement returns void\nvar v: void = (function () {})();\n\n// FunctionExpression f with no return type annotation and directly references f in its body returns any\nvar a: any = function f() {\n  return f;\n};\nvar a: any = function f() {\n  return f();\n};\n\n// FunctionExpression f with no return type annotation and indirectly references f in its body returns any\nvar a: any = function f() {\n  var x = f;\n  return x;\n};\n\n// Two mutually recursive function implementations with no return type annotations\nfunction rec1() {\n  return rec2();\n}\nfunction rec2() {\n  return rec1();\n}\nvar a = rec1();\nvar a = rec2();\n\n// Two mutually recursive function implementations with return type annotation in one\nfunction rec3(): number {\n  return rec4();\n}\nfunction rec4() {\n  return rec3();\n}\nvar n: number;\nvar n = rec3();\nvar n = rec4();\n\n// FunctionExpression with no return type annotation and returns a number\nvar n = (function () {\n  return 3;\n})();\n\n// FunctionExpression with no return type annotation and returns null\nvar nu = null;\nvar nu = (function () {\n  return null;\n})();\n\n// FunctionExpression with no return type annotation and returns undefined\nvar un = undefined;\nvar un = (function () {\n  return undefined;\n})();\n\n// FunctionExpression with no return type annotation and returns a type parameter type\nvar n = (function <T>(x: T) {\n  return x;\n})(4);\n\n// FunctionExpression with no return type annotation and returns a constrained type parameter type\nvar n = (function <T extends {}>(x: T) {\n  return x;\n})(4);\n\n// FunctionExpression with no return type annotation with multiple return statements with identical types\nvar n = (function () {\n  return 3;\n  return 5;\n})();\n\n// Otherwise, the inferred return type is the first of the types of the return statement expressions\n// in the function body that is a supertype of each of the others,\n// ignoring return statements with no expressions.\n// A compile - time error occurs if no return statement expression has a type that is a supertype of each of the others.\n// FunctionExpression with no return type annotation with multiple return statements with subtype relation between returns\nclass Base {\n  private m;\n}\nclass Derived extends Base {\n  private q;\n}\nvar b: Base;\nvar b = (function () {\n  return new Base();\n  return new Derived();\n})();\n\n// FunctionExpression with no return type annotation with multiple return statements with one a recursive call\nvar a = (function f() {\n  return new Base();\n  return new Derived();\n  return f(); // ?\n})();\n\n// FunctionExpression with non -void return type annotation with a single throw statement\nundefined ===\n  function (): number {\n    throw undefined;\n  };\n\n// Type of 'this' in function implementation is 'any'\nfunction thisFunc() {\n  var x = this;\n  var x: any;\n}\n\n// Function signature with optional parameter, no type annotation and initializer has initializer's type\nfunction opt1(n = 4) {\n  var m = n;\n  var m: number;\n}\n\n// Function signature with optional parameter, no type annotation and initializer has initializer's widened type\nfunction opt2(n = { x: null, y: undefined }) {\n  var m = n;\n  var m: { x: any; y: any };\n}\n\n// Function signature with initializer referencing other parameter to the left\nfunction opt3(n: number, m = n) {\n  var y = m;\n  var y: number;\n}\n\n// Function signature with optional parameter has correct codegen\n// (tested above)\n\n// FunctionExpression with non -void return type annotation return with no expression\nfunction f6(): number {\n  return;\n}\n\nclass Derived2 extends Base {\n  private r: string;\n}\nclass AnotherClass {\n  private x;\n}\n// if f is a contextually typed function expression, the inferred return type is the union type\n// of the types of the return statement expressions in the function body,\n// ignoring return statements with no expressions.\nvar f7: (x: number) => string | number = (x) => {\n  // should be (x: number) => number | string\n  if (x < 0) {\n    return x;\n  }\n  return x.toString();\n};\nvar f8: (x: number) => any = (x) => {\n  // should be (x: number) => Base\n  return new Base();\n  return new Derived2();\n};\nvar f9: (x: number) => any = (x) => {\n  // should be (x: number) => Base\n  return new Base();\n  return new Derived();\n  return new Derived2();\n};\nvar f10: (x: number) => any = (x) => {\n  // should be (x: number) => Derived | Derived1\n  return new Derived();\n  return new Derived2();\n};\nvar f11: (x: number) => any = (x) => {\n  // should be (x: number) => Base | AnotherClass\n  return new Base();\n  return new AnotherClass();\n};\nvar f12: (x: number) => any = (x) => {\n  // should be (x: number) => Base | AnotherClass\n  return new Base();\n  return; // should be ignored\n  return new AnotherClass();\n};\n"

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="functionImplementations.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestConformance_Types_Moduledeclaration:
    """Tests for conformance_types_moduleDeclaration formatting."""

    def test_0000_moduleDeclaration_ts(self, prettier_binary):
        """Test: moduleDeclaration.ts"""
        input_code = 'module A {\n    export class A {\n    }\n}\n\ndeclare module "B" {\n    export class B {\n    }\n}\n'
        expected = 'module A {\n  export class A {}\n}\n\ndeclare module "B" {\n  export class B {}\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="moduleDeclaration.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestConformance_Types_Tuple:
    """Tests for conformance_types_tuple formatting."""

    def test_0000_wideningTuples3_ts(self, prettier_binary):
        """Test: wideningTuples3.ts"""
        input_code = '//@noImplicitAny: true\nvar a: [any];\n\nvar b = a = [undefined, null];\n'
        expected = '//@noImplicitAny: true\nvar a: [any];\n\nvar b = (a = [undefined, null]);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="wideningTuples3.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestConformance_Types_Union:
    """Tests for conformance_types_union formatting."""

    def test_0000_unionTypeIndexSignature_ts(self, prettier_binary):
        """Test: unionTypeIndexSignature.ts"""
        input_code = '\ufeffvar numOrDate: number | Date;\nvar anyVar: number;\n\n// If each type in U has a string index signature, \n// U has a string index signature of a union type of the types of the string index signatures from each type in U.\n\nvar unionOfDifferentReturnType: { [a: string]: number; } | { [a: string]: Date; };\nnumOrDate = unionOfDifferentReturnType["hello"]; // number | Date\nnumOrDate = unionOfDifferentReturnType[10]; // number | Date\n\nvar unionOfTypesWithAndWithoutStringSignature: { [a: string]: number; } | boolean;\nanyVar = unionOfTypesWithAndWithoutStringSignature["hello"]; // any\nanyVar = unionOfTypesWithAndWithoutStringSignature[10]; // any\n\n// If each type in U has a numeric index signature, \n// U has a numeric index signature of a union type of the types of the numeric index signatures from each type in U.\nvar unionOfDifferentReturnType1: { [a: number]: number; } | { [a: number]: Date; };\nnumOrDate = unionOfDifferentReturnType1["hello"]; // any\nnumOrDate = unionOfDifferentReturnType1[10]; // number | Date\n\nvar unionOfTypesWithAndWithoutStringSignature1: { [a: number]: number; } | boolean;\nanyVar = unionOfTypesWithAndWithoutStringSignature1["hello"]; // any\nanyVar = unionOfTypesWithAndWithoutStringSignature1[10]; // any\n'
        expected = '\ufeffvar numOrDate: number | Date;\nvar anyVar: number;\n\n// If each type in U has a string index signature,\n// U has a string index signature of a union type of the types of the string index signatures from each type in U.\n\nvar unionOfDifferentReturnType: { [a: string]: number } | { [a: string]: Date };\nnumOrDate = unionOfDifferentReturnType["hello"]; // number | Date\nnumOrDate = unionOfDifferentReturnType[10]; // number | Date\n\nvar unionOfTypesWithAndWithoutStringSignature:\n  | { [a: string]: number }\n  | boolean;\nanyVar = unionOfTypesWithAndWithoutStringSignature["hello"]; // any\nanyVar = unionOfTypesWithAndWithoutStringSignature[10]; // any\n\n// If each type in U has a numeric index signature,\n// U has a numeric index signature of a union type of the types of the numeric index signatures from each type in U.\nvar unionOfDifferentReturnType1:\n  | { [a: number]: number }\n  | { [a: number]: Date };\nnumOrDate = unionOfDifferentReturnType1["hello"]; // any\nnumOrDate = unionOfDifferentReturnType1[10]; // number | Date\n\nvar unionOfTypesWithAndWithoutStringSignature1:\n  | { [a: number]: number }\n  | boolean;\nanyVar = unionOfTypesWithAndWithoutStringSignature1["hello"]; // any\nanyVar = unionOfTypesWithAndWithoutStringSignature1[10]; // any\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="unionTypeIndexSignature.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestCursor:
    """Tests for cursor formatting."""

    def test_0000_method_signature_ts(self, prettier_binary):
        """Test: method-signature.ts"""
        input_code = 'interface A {\n  foo(): T;\n}\n'
        expected = 'interface A {\n  foo(): T;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="method-signature.ts", cursorOffset=21
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestCustom_Call:
    """Tests for custom_call formatting."""

    def test_0000_callSignature_ts(self, prettier_binary):
        """Test: callSignature.ts"""
        input_code = 'interface I {\n    ();\n    (): void;\n    <T, U>(arg: T);\n    <T, U>(arg: T): U;\n}\n\nPromise.all<void>([]);\n'
        expected = 'interface I {\n  ();\n  (): void;\n  <T, U>(arg: T);\n  <T, U>(arg: T): U;\n}\n\nPromise.all<void>([]);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="callSignature.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestDeclare:
    """Tests for declare formatting."""

    def test_0000_declare_enum_ts(self, prettier_binary):
        """Test: declare_enum.ts"""
        input_code = 'declare const enum Foo {}\ndeclare enum Bar {}\n'
        expected = 'declare const enum Foo {}\ndeclare enum Bar {}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="declare_enum.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestDecorators_Ts:
    """Tests for decorators-ts formatting."""

    def test_0000_method_decorator_ts(self, prettier_binary):
        """Test: method-decorator.ts"""
        input_code = 'class Greeter {\n  greeting: string;\n  constructor(message: string) {\n    this.greeting = message;\n  }\n\n  @enumerable(false)\n  greet() {\n    return "Hello, " + this.greeting;\n  }\n}\n'
        expected = 'class Greeter {\n  greeting: string;\n  constructor(message: string) {\n    this.greeting = message;\n  }\n\n  @enumerable(false)\n  greet() {\n    return "Hello, " + this.greeting;\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="method-decorator.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestDestructuring:
    """Tests for destructuring formatting."""

    def test_0000_destructuring_ts(self, prettier_binary):
        """Test: destructuring.ts"""
        input_code = '({ foo = [] } = bar);\n\nfunction f({ x }?) {}\nfunction g([ x ]?) {}\n'
        expected = '({ foo = [] } = bar);\n\nfunction f({ x }?) {}\nfunction g([x]?) {}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="destructuring.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestEnd_Of_Line:
    """Tests for end-of-line formatting."""

    def test_0000_multiline_ts(self, prettier_binary):
        """Test: multiline.ts"""
        input_code = "type IAmIncredibleLongParameterType = {};\nconst IAmAnotherFunctionName = (_0: IAmIncredibleLongParameterType) => {};\nexport const IAmIncredibleLongFunctionName = IAmAnotherFunctionName(\n  (_0: IAmIncredibleLongParameterType) => {\n    setTimeout(() => {\n      /*\n          Multiline comment\n          Multiline comment\n          Multiline comment\n      */\n      console.log(\n        'Multiline string\\\n         Multiline string\\\n         Multiline string'\n      );\n      console.log(\n        `Multiline \\n string\\\n         Multiline string\\\n         Multiline string`\n      );\n    });\n  }\n);\n"
        expected = 'type IAmIncredibleLongParameterType = {};\nconst IAmAnotherFunctionName = (_0: IAmIncredibleLongParameterType) => {};\nexport const IAmIncredibleLongFunctionName = IAmAnotherFunctionName(\n  (_0: IAmIncredibleLongParameterType) => {\n    setTimeout(() => {\n      /*\n          Multiline comment\n          Multiline comment\n          Multiline comment\n      */\n      console.log(\n        "Multiline string\\\n         Multiline string\\\n         Multiline string",\n      );\n      console.log(\n        `Multiline \\n string\\\n         Multiline string\\\n         Multiline string`,\n      );\n    });\n  },\n);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="multiline.ts", endOfLine="crlf"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestEnum:
    """Tests for enum formatting."""

    def test_0000_multiline_ts(self, prettier_binary):
        """Test: multiline.ts"""
        input_code = 'declare enum\nE\n{}\n'
        expected = 'declare enum E {}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="multiline.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestError_Recovery:
    """Tests for error-recovery formatting."""

    def test_0000_index_signature_ts(self, prettier_binary):
        """Test: index-signature.ts"""
        input_code = 'type A = { [key: string] };\n\ntype TwoParams = {\n  [a: string, b: string]: string;\n};\ntype ThreeParams = {\n  [a: string, b: string, c: string]: string;\n};\n\ntype TooLong = {\n  [loooooooooooooooooooooooooong: string, looooooooooooooooooooooooooooooooooooooong: string]: string;\n}\ntype TooLong81 = { [loooooooooooooooooooooooooong: string, loooooooooooooooooong: string]: string; }\ntype TooLong80 = { [loooooooooooooooooooooooooong: string, looooooooooooooooong: string]: string; }\n\n// note lack of trailing comma in the index signature\ntype TooLongSingleParam = {\n  [looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooong: string]: string;\n}\n'
        expected = 'type A = { [key: string] };\n\ntype TwoParams = {\n  [a: string, b: string]: string;\n};\ntype ThreeParams = {\n  [a: string, b: string, c: string]: string;\n};\n\ntype TooLong = {\n  [\n    loooooooooooooooooooooooooong: string,\n    looooooooooooooooooooooooooooooooooooooong: string,\n  ]: string;\n};\ntype TooLong81 = {\n  [\n    loooooooooooooooooooooooooong: string,\n    loooooooooooooooooong: string,\n  ]: string;\n};\ntype TooLong80 = {\n  [loooooooooooooooooooooooooong: string, looooooooooooooooong: string]: string;\n};\n\n// note lack of trailing comma in the index signature\ntype TooLongSingleParam = {\n  [\n    looooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooong: string\n  ]: string;\n};\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="index-signature.ts", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestImport_Type:
    """Tests for import-type formatting."""

    def test_0000_import_type_ts(self, prettier_binary):
        """Test: import-type.ts"""
        input_code = '// ref: https://github.com/Microsoft/TypeScript/pull/22592\n\nexport const x: import("./foo") = { x: 0, y: 0 };\n\nexport let y: import("./foo2").Bar.I = { a: "", b: 0 };\n\nexport let shim: typeof import("./foo2") = {\n    Bar: Bar2\n};\n\nexport interface Foo {\n    bar: import(\'immutable\').Map<string, int>;\n}\n\ntype X = A<import("B").C<any>>;\n'
        expected = "// ref: https://github.com/Microsoft/TypeScript/pull/22592\n\nexport const x: import('./foo') = { x: 0, y: 0 };\n\nexport let y: import('./foo2').Bar.I = { a: '', b: 0 };\n\nexport let shim: typeof import('./foo2') = {\n  Bar: Bar2,\n};\n\nexport interface Foo {\n  bar: import('immutable').Map<string, int>;\n}\n\ntype X = A<import('B').C<any>>;\n"

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="import-type.ts", singleQuote=True
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestInterface:
    """Tests for interface formatting."""

    def test_0000_comments_generic_ts(self, prettier_binary):
        """Test: comments-generic.ts"""
        input_code = 'interface ReallyReallyLongName<\n  TypeArgumentNumberOne,\n  TypeArgumentNumberTwo,\n  TypeArgumentNumberThree\n> // 1\nextends BaseInterface {}\n\ninterface ReallyReallyLongName2<\n  TypeArgumentNumberOne,\n  TypeArgumentNumberTwo,\n  TypeArgumentNumberThree\n> // 1\n// 2\nextends BaseInterface {}\n\ninterface ReallyReallyLongName3<\n  TypeArgumentNumberOne,\n  TypeArgumentNumberTwo,\n  TypeArgumentNumberThree\n> // 1\n// 2\nextends BaseInterface // 3\n{}\n\ninterface Foo<\n  FOOOOOOOOOOOOOOOOOOOOOOOOOO,\n  FOOOOOOOOOOOOOOOOOOOOOOOOOO,\n  FOOOOOOOOOOOOOOOOOOOOOOOOOO\n> // comments\n  extends Foo {}\n'
        expected = 'interface ReallyReallyLongName<\n  TypeArgumentNumberOne,\n  TypeArgumentNumberTwo,\n  TypeArgumentNumberThree,\n> // 1\n  extends BaseInterface {}\n\ninterface ReallyReallyLongName2<\n  TypeArgumentNumberOne,\n  TypeArgumentNumberTwo,\n  TypeArgumentNumberThree,\n> // 1\n  // 2\n  extends BaseInterface {}\n\ninterface ReallyReallyLongName3<\n  TypeArgumentNumberOne,\n  TypeArgumentNumberTwo,\n  TypeArgumentNumberThree,\n> // 1\n  // 2\n  extends BaseInterface {\n  // 3\n}\n\ninterface Foo<\n  FOOOOOOOOOOOOOOOOOOOOOOOOOO,\n  FOOOOOOOOOOOOOOOOOOOOOOOOOO,\n  FOOOOOOOOOOOOOOOOOOOOOOOOOO,\n> // comments\n  extends Foo {}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="comments-generic.ts", semi=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestIntersection_Mutiple_Comments:
    """Tests for intersection_mutiple-comments formatting."""

    def test_0000_test_17192_ts(self, prettier_binary):
        """Test: 17192.ts"""
        input_code = "export type ErrorLike =\n  SerializedProps<Error> &\n  // cause is a new addition to Error that is not yet available in all runtimes. We have added\n  // it to try and pinpoint additional reasoning for failures such as Node's fetch.\n  // https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/cause\n  { cause?: unknown };\n\nexport type ErrorLike2 =\n  SerializedProps<Error> & // cause is a new addition to Error that is not yet available in all runtimes. We have added\n  // it to try and pinpoint additional reasoning for failures such as Node's fetch.\n  // https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/cause\n  { cause?: unknown };\n"
        expected = "export type ErrorLike = SerializedProps<Error> &\n  // cause is a new addition to Error that is not yet available in all runtimes. We have added\n  // it to try and pinpoint additional reasoning for failures such as Node's fetch.\n  // https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/cause\n  { cause?: unknown };\n\nexport type ErrorLike2 = SerializedProps<Error> & // cause is a new addition to Error that is not yet available in all runtimes. We have added\n  // it to try and pinpoint additional reasoning for failures such as Node's fetch.\n  // https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/cause\n  { cause?: unknown };\n"

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="17192.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestKeywords:
    """Tests for keywords formatting."""

    def test_0000_keywords_ts(self, prettier_binary):
        """Test: keywords.ts"""
        input_code = 'module Y4 {\n    enum Color { Blue, Red }\n}\n\nmodule YY3 {\n    module Module {\n        class A { s: string }\n    }\n}\n\nmodule YY4 {\n    enum Color { Blue, Red }\n}\n\nmodule YYY3 {\n    module Module {\n        class A { s: string }\n    }\n}\n\nmodule YYY4 {\n    enum Color { Blue, Red }\n}\n'
        expected = 'module Y4 {\n  enum Color {\n    Blue,\n    Red,\n  }\n}\n\nmodule YY3 {\n  module Module {\n    class A {\n      s: string;\n    }\n  }\n}\n\nmodule YY4 {\n  enum Color {\n    Blue,\n    Red,\n  }\n}\n\nmodule YYY3 {\n  module Module {\n    class A {\n      s: string;\n    }\n  }\n}\n\nmodule YYY4 {\n  enum Color {\n    Blue,\n    Red,\n  }\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="keywords.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestMapped_Type:
    """Tests for mapped-type formatting."""

    def test_0000_intersection_ts(self, prettier_binary):
        """Test: intersection.ts"""
        input_code = 'type Example = {\n  [A in B]: T;\n} & {\n  [A in B]: T;\n};\n'
        expected = 'type Example = {\n  [A in B]: T;\n} & {\n  [A in B]: T;\n};\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="intersection.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestMethod:
    """Tests for method formatting."""

    def test_0000_issue_10352_consistency_ts(self, prettier_binary):
        """Test: issue-10352-consistency.ts"""
        input_code = 'export interface Store {\n  getRecord(collectionName: string, documentPath: string): TaskEither<Error, Option<GenericRecord>>;\n}\n\nexport default class StoreImpl extends Service implements Store {\n  getRecord(collectionName: string, documentPath: string): TaskEither<Error, Option<GenericRecord>> {\n    // Do some stuff.\n  }\n}\n\nexport function loadPlugin(\n  name: string,\n  dirname: string,\n): { filepath: string, value: mixed } {\n  // ...\n}\n'
        expected = 'export interface Store {\n  getRecord(\n    collectionName: string,\n    documentPath: string,\n  ): TaskEither<Error, Option<GenericRecord>>;\n}\n\nexport default class StoreImpl extends Service implements Store {\n  getRecord(\n    collectionName: string,\n    documentPath: string,\n  ): TaskEither<Error, Option<GenericRecord>> {\n    // Do some stuff.\n  }\n}\n\nexport function loadPlugin(\n  name: string,\n  dirname: string,\n): { filepath: string; value: mixed } {\n  // ...\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="issue-10352-consistency.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestNo_Semi:
    """Tests for no-semi formatting."""

    def test_0000_no_semi_ts(self, prettier_binary):
        """Test: no-semi.ts"""
        input_code = 'class A {\n  bar: A;\n  [baz]\n\n  // none of the semicolons above this comment can be omitted.\n  // none of the semicolons below this comment are necessary.\n\n  bar: A;\n  private [baz]\n  readonly [qux]\n}\n'
        expected = 'class A {\n  bar: A;\n  [baz];\n\n  // none of the semicolons above this comment can be omitted.\n  // none of the semicolons below this comment are necessary.\n\n  bar: A;\n  private [baz];\n  readonly [qux];\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="no-semi.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestOverride_Modifiers:
    """Tests for override-modifiers formatting."""

    def test_0000_override_modifier_ts(self, prettier_binary):
        """Test: override-modifier.ts"""
        input_code = 'class MyClass extends BaseClass {\n  override show() {}\n  public override show() {}\n  override size = 5;\n  override readonly size = 5;\n  abstract override foo: string;\n  static override foo: string;\n}\n'
        expected = 'class MyClass extends BaseClass {\n  override show() {}\n  public override show() {}\n  override size = 5;\n  override readonly size = 5;\n  abstract override foo: string;\n  static override foo: string;\n}\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="override-modifier.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestRest_Type:
    """Tests for rest-type formatting."""

    def test_0000_infer_type_ts(self, prettier_binary):
        """Test: infer-type.ts"""
        input_code = 'type Tail<T extends any[]> = T extends [infer U, ...infer R] ? R : never;\n\n// should remove parens from this, to avoid a type issue with TypeScript 4.0:\ntype Tail2<T extends any[]> = T extends [infer U, ...(infer R)] ? R : never;\n\n// but not remove parens from this:\ntype Tail3<T extends any[]> = T extends [infer U, ...(infer R)[]] ? R : never;\n\ntype ReduceNextElement<\n  T extends readonly unknown[]\n> = T extends readonly [infer V, ...infer R] ? [V, R] : never\n'
        expected = 'type Tail<T extends any[]> = T extends [infer U, ...infer R] ? R : never;\n\n// should remove parens from this, to avoid a type issue with TypeScript 4.0:\ntype Tail2<T extends any[]> = T extends [infer U, ...infer R] ? R : never;\n\n// but not remove parens from this:\ntype Tail3<T extends any[]> = T extends [infer U, ...(infer R)[]] ? R : never;\n\ntype ReduceNextElement<T extends readonly unknown[]> = T extends readonly [\n  infer V,\n  ...infer R,\n]\n  ? [V, R]\n  : never;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="infer-type.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestSatisfies_Operators:
    """Tests for satisfies-operators formatting."""

    def test_0000_argument_expansion_ts(self, prettier_binary):
        """Test: argument-expansion.ts"""
        input_code = 'const bar1 = [1,2,3].reduce((carry, value) => {\n  return [...carry, value];\n}, ([] satisfies unknown) satisfies number[]);\n\nconst bar2 = [1,2,3].reduce((carry, value) => {\n  return [...carry, value];\n}, ([1, 2, 3] satisfies unknown) satisfies number[]);\n\nconst bar3 = [1,2,3].reduce((carry, value) => {\n  return {...carry, [value]: true};\n}, ({} satisfies unknown) satisfies {[key: number]: boolean});\n\nconst bar4 = [1,2,3].reduce((carry, value) => {\n  return {...carry, [value]: true};\n}, ({1: true} satisfies unknown) satisfies {[key: number]: boolean});\n\nconst bar5 = [1,2,3].reduce((carry, value) => {\n  return [...carry, value];\n}, [] satisfies foo);\n'
        expected = 'const bar1 = [1, 2, 3].reduce(\n  (carry, value) => {\n    return [...carry, value];\n  },\n  [] satisfies unknown satisfies number[],\n);\n\nconst bar2 = [1, 2, 3].reduce(\n  (carry, value) => {\n    return [...carry, value];\n  },\n  [1, 2, 3] satisfies unknown satisfies number[],\n);\n\nconst bar3 = [1, 2, 3].reduce(\n  (carry, value) => {\n    return { ...carry, [value]: true };\n  },\n  {} satisfies unknown satisfies { [key: number]: boolean },\n);\n\nconst bar4 = [1, 2, 3].reduce(\n  (carry, value) => {\n    return { ...carry, [value]: true };\n  },\n  { 1: true } satisfies unknown satisfies { [key: number]: boolean },\n);\n\nconst bar5 = [1, 2, 3].reduce((carry, value) => {\n  return [...carry, value];\n}, [] satisfies foo);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="argument-expansion.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0001_gt_lt_ts(self, prettier_binary):
        """Test: gt-lt.ts"""
        input_code = 'x satisfies boolean <= y; // (x satisfies boolean) <= y;\nx satisfies boolean ?? y; // (x satisfies boolean) ?? y;\n'
        expected = ';(x satisfies boolean) <= y // (x satisfies boolean) <= y;\n;(x satisfies boolean) ?? y // (x satisfies boolean) ?? y;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="gt-lt.ts", semi=False
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

    def test_0002_template_literal_ts(self, prettier_binary):
        """Test: template-literal.ts"""
        input_code = 'const a = `${(foo + bar) satisfies baz}`;\nconst b = `${(veryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryLongFoo + bar) satisfies baz}`;\nconst b = `${(foo + veryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryLongBar) satisfies baz}`;\nconst b = `${(foo + bar) satisfies veryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryLongBaz}`;\nconst b = `${(veryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryLongFoo + veryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryLongBar) satisfies veryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryLongBaz}`;\n'
        expected = 'const a = `${(foo + bar) satisfies baz}`;\nconst b = `${(veryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryLongFoo + bar) satisfies baz}`;\nconst b = `${(foo + veryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryLongBar) satisfies baz}`;\nconst b = `${(foo + bar) satisfies veryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryLongBaz}`;\nconst b = `${(veryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryLongFoo + veryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryLongBar) satisfies veryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryLongBaz}`;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="template-literal.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestTemplate_Literals:
    """Tests for template-literals formatting."""

    def test_0000_as_expression_ts(self, prettier_binary):
        """Test: as-expression.ts"""
        input_code = 'const a = `${(foo + bar) as baz}`;\nconst b = `${(veryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryLongFoo + bar) as baz}`;\nconst b = `${(foo + veryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryLongBar) as baz}`;\nconst b = `${(foo + bar) as veryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryLongBaz}`;\nconst b = `${(veryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryLongFoo + veryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryLongBar) as veryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryLongBaz}`;\n'
        expected = 'const a = `${(foo + bar) as baz}`;\nconst b = `${(veryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryLongFoo + bar) as baz}`;\nconst b = `${(foo + veryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryLongBar) as baz}`;\nconst b = `${(foo + bar) as veryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryLongBaz}`;\nconst b = `${(veryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryLongFoo + veryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryLongBar) as veryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryVeryLongBaz}`;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="as-expression.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestTop_Level_Await:
    """Tests for top-level-await formatting."""

    def test_0000_test_ts(self, prettier_binary):
        """Test: test.ts"""
        input_code = 'await(1);\n'
        expected = 'await(1);\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="test.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestTrailing_Comma:
    """Tests for trailing-comma formatting."""

    def test_0000_trailing_ts(self, prettier_binary):
        """Test: trailing.ts"""
        input_code = 'export class BaseSingleLevelProfileTargeting<\n\tT extends ValidSingleLevelProfileNode,\n> {\n}\n\nenum Enum {\n\tx = 1,\n\ty = 2,\n}\n\nconst {\n  longKeySoThisWillGoOnMultipleLines,\n  longKeySoThisWillGoOnMultipleLines2,\n  longKeySoThisWillGoOnMultipleLines3,\n  ...rest,\n} = something;\n'
        expected = 'export class BaseSingleLevelProfileTargeting<\n  T extends ValidSingleLevelProfileNode,\n> {}\n\nenum Enum {\n  x = 1,\n  y = 2,\n}\n\nconst {\n  longKeySoThisWillGoOnMultipleLines,\n  longKeySoThisWillGoOnMultipleLines2,\n  longKeySoThisWillGoOnMultipleLines3,\n  ...rest\n} = something;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="trailing.ts", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestTsx:
    """Tests for tsx formatting."""

    def test_0000_url_tsx(self, prettier_binary):
        """Test: url.tsx"""
        input_code = 'const link = <a href="example.com">http://example.com</a>;\n\nconst first = <div>http://example.com</div>;\n\n const second = <>http://example.com</>;\n\n const third = <div><br />http://example.com</div>;\n\n const fourth = <div><span></span>http://example.com</div>;\n\n const fifth = <div>{}http://example.com</div>;\n'
        expected = 'const link = <a href="example.com">http://example.com</a>;\n\nconst first = <div>http://example.com</div>;\n\nconst second = <>http://example.com</>;\n\nconst third = (\n  <div>\n    <br />\n    http://example.com\n  </div>\n);\n\nconst fourth = (\n  <div>\n    <span></span>http://example.com\n  </div>\n);\n\nconst fifth = <div>{}http://example.com</div>;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="url.tsx"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestTsx_Comma:
    """Tests for tsx_comma formatting."""

    def test_0000_snippet_test_mjs(self, prettier_binary):
        """Test: snippet: test.mjs"""
        input_code = 'const A = <T,>() => {}'
        expected = 'const A = <T,>() => {};\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="snippet: test.mjs"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestTuple:
    """Tests for tuple formatting."""

    def test_0000_trailing_comma_trailing_rest_ts(self, prettier_binary):
        """Test: trailing-comma-trailing-rest.ts"""
        input_code = 'type ValidateArgs = [\n\t{\n\t\t[key: string]: any;\n\t},\n\tstring,\n\tstring,\n\t...string[],\n];\n'
        expected = 'type ValidateArgs = [\n  {\n    [key: string]: any;\n  },\n  string,\n  string,\n  ...string[],\n];\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="trailing-comma-trailing-rest.ts", trailingComma="es5"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestType_Params_Consistent:
    """Tests for type-params_consistent formatting."""

    def test_0000_flow_only_ts(self, prettier_binary):
        """Test: flow-only.ts"""
        input_code = '\nconst foo6: Fooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooo<empty> = a;\nconst foo7: Fooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooo<mixed> = a;\n'
        expected = 'const foo6: Fooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooo<empty> =\n  a;\nconst foo7: Fooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooo<mixed> =\n  a;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="flow-only.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestTypeof:
    """Tests for typeof formatting."""

    def test_0000_typeof_ts(self, prettier_binary):
        """Test: typeof.ts"""
        input_code = 'type A = (typeof node.children)[number];\ntype B = (typeof node.children)[];\ntype C = ((typeof node.children)[number])[];\ntype D = number[(typeof node.children)];\n'
        expected = 'type A = (typeof node.children)[number];\ntype B = (typeof node.children)[];\ntype C = (typeof node.children)[number][];\ntype D = number[typeof node.children];\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="typeof.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"


class TestUnion_Consistent_With_Flow:
    """Tests for union_consistent-with-flow formatting."""

    def test_0000_single_type_ts(self, prettier_binary):
        """Test: single-type.ts"""
        input_code = 'type A1 =\n  | (\n    | (\n      | (\n          | A\n          // A comment to force break\n          | B\n        )\n    )\n  );\ntype A2 =\n  | (\n    | (\n          | A\n          // A comment to force break\n          | B\n        )\n    | (\n          | A\n          // A comment to force break\n          | B\n        )\n  );\ntype A3 =\n  | ( | (\n          | A\n          // A comment to force break\n          | B\n        ) );\ntype A4 =\n  | ( | ( | (\n          | A\n          // A comment to force break\n          | B\n        ) ) );\ntype A5 =\n  | (\n    | (\n      | { key: string }\n      | { key: string }\n      | { key: string }\n      | { key: string }\n    )\n    | { key: string }\n    | { key: string }\n  );\ntype A6 = | (\n  /*1*/ | (\n    | (\n          | A\n          // A comment to force break\n          | B\n        )\n  )\n  );\n\ntype B1 =\n  | (\n    & (\n      (\n          | A\n          // A comment to force break\n          | B\n        )\n    )\n  );\ntype B2 =\n  | (\n    & (\n      | (\n        & (\n          (\n          | A\n          // A comment to force break\n          | B\n        )\n        )\n      )\n    )\n  );\n'
        expected = 'type A1 =\n  | A\n  // A comment to force break\n  | B;\ntype A2 =\n  | (\n      | A\n      // A comment to force break\n      | B\n    )\n  | (\n      | A\n      // A comment to force break\n      | B\n    );\ntype A3 =\n  | A\n  // A comment to force break\n  | B;\ntype A4 =\n  | A\n  // A comment to force break\n  | B;\ntype A5 =\n  | ({ key: string } | { key: string } | { key: string } | { key: string })\n  | { key: string }\n  | { key: string };\ntype A6 = /*1*/\n  | A\n  // A comment to force break\n  | B;\n\ntype B1 =\n  | A\n  // A comment to force break\n  | B;\ntype B2 =\n  | A\n  // A comment to force break\n  | B;\n'

        result = prettier_binary.format_code(
            input_code,
            parser="typescript",
            print_width=80, stdin_file_path="single-type.ts"
        )

        assert result.returncode == 0, f"Prettier failed: {result.stderr}"
        actual = result.stdout
        # Remove trailing newline for comparison if present
        if actual.endswith("\n") and not expected.endswith("\n"):
            actual = actual[:-1]
        assert actual == expected, f"Output mismatch:\nExpected:\n{expected}\n\nActual:\n{actual}"

