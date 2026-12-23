#!/usr/bin/env python3
"""Regression tests for high-confidence Java readability and Wind layering guards."""

import tempfile
import unittest
from pathlib import Path

from check_wind_conventions import check_nested_ternary_expressions, run


class ReadabilityBoundaryTests(unittest.TestCase):
    def write_source(self, root: Path, name: str, source: str) -> Path:
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(source, encoding="utf-8")
        return path

    def finding_shape(self, findings):
        return [(item.severity, item.path.as_posix(), item.line_no) for item in findings]

    def testJSpecifyChecksOnlyTheDeclaredFieldReference(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            name = "src/main/java/sample/Labels.java"
            self.write_source(root, name, """package sample;
import org.jspecify.annotations.NonNull;
import org.jspecify.annotations.Nullable;
import java.util.List;
import java.util.Objects;
class Labels {
    @NonNull private final String code = "A";
    private @NonNull List<@Nullable String> labels = List.of();
    private @Nullable String note;
    private List<@NonNull String> tags;

    String read(@NonNull Labels other, @Nullable String code) {
        Objects.requireNonNull(other.note);
        Objects.requireNonNull(other.getNote());
        // Objects.requireNonNull(other);
        if (code == null || tags == null || note == null) return "missing";
        if (this.code == null) return "default";
        return Objects.requireNonNull(labels).toString();
    }

    @Nullable String getNote() { return note; }
    boolean present() { return null != code; }
    void check() { assert code != null; }
}
""")
            for profile in ("java", "wind"):
                with self.subTest(profile=profile):
                    findings = run(root, profile=profile)
                    self.assertEqual([("WARN", name, n) for n in (17, 18, 22, 23)], self.finding_shape(findings))
                    self.assertTrue(all("非空字段" in item.message for item in findings))

    def testJSpecifyFieldScopeAndShadowing(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_source(root, "sample/package-info.java", "@org.jspecify.annotations.NullMarked package sample;")
            self.write_source(root, "sample/Names.java", """package sample;
class Names {
    private String name = "A";
    boolean available() { return name != null; }
    boolean local() { String name = null; return name != null; }
    boolean different(sample.sub.Other other) { return other.name == null; }
}
""")
            self.write_source(root, "sample/Legacy.java", """package sample;
@org.jspecify.annotations.NullUnmarked
class Legacy {
    private String name;
    boolean missing() { return this.name == null; }
}
""")
            self.write_source(root, "sample/sub/Other.java", """package sample.sub;
import lombok.NonNull;
public class Other {
    @NonNull public String name;
    boolean missing() { return this.name == null; }
}
""")
            self.assertEqual([("WARN", "sample/Names.java", 4)], self.finding_shape(run(root, profile="java")))

    def testJSpecifyExcludesInitializationAndUnrelatedExpressions(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_source(root, "sample/Label.java", """package sample;
import org.jspecify.annotations.NonNull;
class Label {
    private @NonNull String code;

    public Label() {
        if (this.code == null) this.code = "initial";
    }

    boolean missing(Label other) {
        return other . code == null;
    }
}
""")
            self.write_source(root, "other/package-info.java", "// @NullMarked\npackage other;")
            self.write_source(root, "other/Plain.java", """package other;
class Plain {
    private String note;
    boolean missing() { return note == null; }
}
""")
            self.write_source(root, "sample/Outer.java", """package sample;
import org.jspecify.annotations.*;
@NullMarked
class Outer {
    private String name = "value";
    final Runnable action = new Runnable() {
        @Nullable String name;
        @Override
        public void run() { if (this.name == null) return; }
    };
}
""")
            self.assertEqual([], run(root, profile="java"))

    def testJSpecifyDoesNotInferNonNullFromUnrelatedAnnotations(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_source(root, "sample/Inputs.java", """package sample;
import java.util.List;
import java.util.Objects;
import org.jspecify.annotations.*;
class Inputs {
    @NullMarked void first(String value) { value.trim(); }
    void second(List<@NonNull String> values) { Objects.requireNonNull(values); }
    void third(String value) { Objects.requireNonNull(value); }
}
""")
            self.write_source(root, "sample/Other.java", """package sample;
import lombok.NonNull;
import java.util.Objects;
class Other {
    void second(@NonNull String value) { Objects.requireNonNull(value); }
}
""")
            self.assertEqual([], run(root, profile="java"))

    def testJSpecifyKeepsTypeAndMethodScopesSeparate(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_source(root, "Label.java", """import org.jspecify.annotations.NonNull;
class Label { @NonNull String code = "A"; boolean missing() { return code == null; } }
""")
            self.write_source(root, "Printer.java", """import org.jspecify.annotations.*;
import java.util.*;
@NullMarked
interface Printer {
    default void print(List<@Nullable String> labels) { Objects.requireNonNull(labels); }
    @NullUnmarked default void other(String memo) { Objects.requireNonNull(memo); }
}
""")
            self.assertEqual([("WARN", "Label.java", 2), ("WARN", "Printer.java", 5)],
                             self.finding_shape(run(root, profile="java")))

    def testStaticOnlyPrivateConstructorMustThrowAssertionError(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            name = "sample/DateSupport.java"
            for body in ("", "// throw new AssertionError();\n", "assert false;",
                         'throw new AssertionError("no instances");', "throw new UnsupportedOperationException();"):
                self.write_source(root, name, f"""package sample;
final class DateSupport {{
    private DateSupport() {{ {body} }}
    static int year() {{ return 2026; }}
}}
""")
                for profile in ("java", "wind"):
                    with self.subTest(body=body, profile=profile):
                        findings = run(root, profile=profile)
                        self.assertEqual([("ERROR", name, 3)], self.finding_shape(findings))
                        self.assertIn("throw new AssertionError();", findings[0].message)

            self.write_source(root, name, """package sample;
@org.jspecify.annotations.NullMarked
final class DateSupport {
    private DateSupport() {}
    @org.jspecify.annotations.NonNull
    static String format() { return "date"; }
}
""")
            self.assertEqual([("ERROR", name, 4)], self.finding_shape(run(root)))

    def testStaticConstructorRulePreservesActualInstances(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_source(root, "sample/Names.java", """final class Names {
    private Names() {
        throw new AssertionError();
    }
    static final String DEFAULT = "default";
}
""")
            self.write_source(root, "sample/KeySupport.java", """final class KeySupport {
    private KeySupport() {}
    static KeySupport create() { return new KeySupport(); }
}
""")
            self.write_source(root, "sample/IdUtils.java", """class IdUtils {
    private IdUtils() {}
    static int max() { return 10; }
    int getId() { return 1; }
}
""")
            self.assertEqual([], run(root))

    def testRejectsPairedNestedTernaries(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path = self.write_source(root, "src/main/java/sample/LabelPolicy.java", """package sample;
class LabelPolicy {
    String label(boolean dependency, boolean value, boolean active) {
        return dependency ? "ready" : value ? "missing" : active ? "active" : "inactive";
    }
}
""")

            findings = check_nested_ternary_expressions(path, root, path.read_text(encoding="utf-8"))

            self.assertEqual(
                [("ERROR", "src/main/java/sample/LabelPolicy.java", 4)] * 2,
                self.finding_shape(findings),
            )

    def testRejectsNestedParenthesizedFalseBranch(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path = self.write_source(root, "src/main/java/sample/Labels.java", """package sample;
class Labels {
    String label(boolean primary, boolean secondary) {
        return primary ? "primary" : (secondary ? "secondary" : "other");
    }
}
""")

            findings = check_nested_ternary_expressions(path, root, path.read_text(encoding="utf-8"))

            self.assertEqual(
                [("ERROR", "src/main/java/sample/Labels.java", 4)],
                self.finding_shape(findings),
            )

    def testRejectsNestedTrueBranch(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path = self.write_source(root, "src/main/java/sample/Labels.java", """package sample;
class Labels {
    String label(boolean primary, boolean secondary) {
        return primary ? (secondary ? "secondary" : "other") : "primary";
    }
}
""")

            findings = check_nested_ternary_expressions(path, root, path.read_text(encoding="utf-8"))

            self.assertEqual(
                [("ERROR", "src/main/java/sample/Labels.java", 4)],
                self.finding_shape(findings),
            )

    def testAcceptsSimpleAndIndependentParenthesizedTernariesAndGenericWildcards(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path = self.write_source(root, "src/main/java/sample/Labels.java", """package sample;
import java.util.List;
class Labels {
    String choose(boolean first, boolean second) {
        List<? extends Number> values = List.of();
        return (first ? "first" : "other") + (second ? "second" : "other");
    }
}
""")

            findings = check_nested_ternary_expressions(path, root, path.read_text(encoding="utf-8"))

            self.assertEqual([], findings)

    def testIgnoresTernaryTokensInCommentsAndStrings(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path = self.write_source(root, "src/main/java/sample/Example.java", """package sample;
class Example {
    String text = "flag ? first : second ? third : fourth";
    // flag ? first : second ? third : fourth
    String label(boolean flag) { return flag ? "yes" : "no"; }
}
""")

            findings = check_nested_ternary_expressions(path, root, path.read_text(encoding="utf-8"))

            self.assertEqual([], findings)


class ControllerMapperBoundaryTests(unittest.TestCase):
    def write_sources(self, root: Path, sources: dict[str, str]) -> None:
        for name, source in sources.items():
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(source, encoding="utf-8")

    def finding_shape(self, findings):
        return [(item.severity, item.path.as_posix(), item.line_no) for item in findings]

    def testWindRejectsControllerMapperFieldAndConstructor(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_sources(root, {
                "src/main/java/sample/dal/mapper/OrderMapper.java": "package sample.dal.mapper; public interface OrderMapper {}",
                "src/main/java/sample/web/OrderController.java": """package sample.web;
import sample.dal.mapper.OrderMapper;
public class OrderController {
    private final OrderMapper orders;
    public OrderController(OrderMapper orders) { this.orders = orders; }
}
""",
            })

            findings = run(root, profile="wind")

            self.assertEqual(
                [
                    ("ERROR", "src/main/java/sample/web/OrderController.java", 4),
                    ("ERROR", "src/main/java/sample/web/OrderController.java", 5),
                ],
                self.finding_shape(findings),
            )

    def testWindRecognizesAnnotatedAndBaseMapperSources(self):
        mapper_sources = (
            """package sample.mapping;
import org.apache.ibatis.annotations.Mapper;
@Mapper
public interface OrderMapper {}
""",
            """package sample.mapping;
import com.baomidou.mybatisplus.core.mapper.BaseMapper;
public interface OrderMapper extends BaseMapper<Order> {}
""",
        )
        for mapper_source in mapper_sources:
            with self.subTest(mapper_source=mapper_source), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                self.write_sources(root, {
                    "src/main/java/sample/mapping/OrderMapper.java": mapper_source,
                    "src/main/java/sample/web/OrderController.java": """package sample.web;
import sample.mapping.OrderMapper;
public class OrderController {
    private final OrderMapper orders;
    public OrderController(OrderMapper orders) { this.orders = orders; }
}
""",
                })

                findings = run(root, profile="wind")

                self.assertEqual(
                    [
                        ("ERROR", "src/main/java/sample/web/OrderController.java", 4),
                        ("ERROR", "src/main/java/sample/web/OrderController.java", 5),
                    ],
                    self.finding_shape(findings),
                )

    def testAllowsServiceAndServiceImplMapperDependency(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_sources(root, {
                "src/main/java/sample/dal/mapper/OrderMapper.java": "package sample.dal.mapper; public interface OrderMapper {}",
                "src/main/java/sample/service/OrderService.java": "package sample.service; public interface OrderService {}",
                "src/main/java/sample/service/impl/OrderServiceImpl.java": """package sample.service.impl;
import sample.dal.mapper.OrderMapper;
import sample.service.OrderService;
public class OrderServiceImpl implements OrderService {
    private final OrderMapper orders;
    public OrderServiceImpl(OrderMapper orders) { this.orders = orders; }
}
""",
                "src/main/java/sample/web/OrderController.java": """package sample.web;
import sample.service.OrderService;
public class OrderController {
    private final OrderService orders;
    public OrderController(OrderService orders) { this.orders = orders; }
}
""",
            })

            findings = run(root, profile="wind")

            self.assertEqual([], findings)

    def testJavaProfileDoesNotApplyWindControllerMapperRule(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_sources(root, {
                "src/main/java/sample/dal/mapper/OrderMapper.java": "package sample.dal.mapper; public interface OrderMapper {}",
                "src/main/java/sample/web/OrderController.java": """package sample.web;
import sample.dal.mapper.OrderMapper;
public class OrderController {
    private final OrderMapper orders;
    public OrderController(OrderMapper orders) { this.orders = orders; }
}
""",
            })

            findings = run(root, profile="java")

            self.assertEqual([], findings)

    def testAllowsConversionOrMapStructMapper(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_sources(root, {
                "src/main/java/sample/conversion/OrderMapper.java": """package sample.conversion;
import org.mapstruct.Mapper;
@Mapper
public interface OrderMapper {}
""",
                "src/main/java/sample/web/OrderController.java": """package sample.web;
import sample.conversion.OrderMapper;
public class OrderController {
    private final OrderMapper orders;
    public OrderController(OrderMapper orders) { this.orders = orders; }
}
""",
            })

            findings = run(root, profile="wind")

            self.assertEqual([], findings)

    def testAllowsMapperWithoutResolvedPersistenceSource(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_sources(root, {
                "src/main/java/sample/web/OrderController.java": """package sample.web;
import external.OrderMapper;
public class OrderController {
    private final OrderMapper orders;
    public OrderController(OrderMapper orders) { this.orders = orders; }
}
""",
            })

            findings = run(root, profile="wind")

            self.assertEqual([], findings)

    def testAllowsAmbiguousPersistenceMapperSource(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.write_sources(root, {
                "src/main/java/sample/dal/mapper/OrderMapper.java": "package sample.dal.mapper; public interface OrderMapper {}",
                "generated/main/java/sample/dal/mapper/OrderMapper.java": "package sample.dal.mapper; public interface OrderMapper {}",
                "src/main/java/sample/web/OrderController.java": """package sample.web;
import sample.dal.mapper.OrderMapper;
public class OrderController {
    private final OrderMapper orders;
    public OrderController(OrderMapper orders) { this.orders = orders; }
}
""",
            })

            findings = run(root, profile="wind")

            self.assertEqual([], findings)


if __name__ == "__main__":
    unittest.main()
