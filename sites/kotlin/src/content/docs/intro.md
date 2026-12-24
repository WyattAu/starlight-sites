---

title: "Introduction to Kotlin"
description: "Kotlin Introduction to Kotlin notes covering key definitions, core concepts, worked examples, and practice questions for effective revision."
date: 2026-04-18
tags:
  - Kotlin
categories:
  - Kotlin
---
import Citations from '@components/Citations.astro'

<!-- Breadcrumb Schema for SEO -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [{"name": "Home", "url": "https://wyattau.com"}, {"name": "kotlin", "url": "https://kotlin.wyattau.com"}, {"name": "Intro", "url": "https://kotlin.wyattau.com/intro"}]
}
</script>

:::note[Coming from Java or another language? Start here]
Read **[Before You Begin: What Kotlin Assumes You Know](/before-you-begin/)**
first. It covers null safety, data classes, sealed classes, coroutines, and
extension functions -- the concepts that make [Kotlin](/glossary/) different from Java, each
defined from the ground up with the Java intuition named and upgraded.
:::

## Overview

Kotlin is a statically typed language targeting the JVM, Android, JavaScript, and native platforms
via LLVM. Developed by JetBrains, it was designed to address Java's verbosity, null safety issues,
And lack of modern language features while maintaining full interoperability.

Key design goals:

- **Null safety at the type level** -- nullable and non-nullable types are distinct;
  `NullPointerException` is largely eliminated at compile time.
- **Concise syntax** -- [type inference](/glossary/), data classes, default parameters, extension functions reduce
  boilerplate significantly versus Java.
- **Full Java interoperability** -- Kotlin compiles to JVM bytecode and can call any Java library
  without wrappers or adapters.
- **Coroutines for [async](/glossary/)** -- first-class language support for suspending functions replaces
  callback hell and reactive boilerplate.

## JVM vs Kotlin/Native vs Kotlin/JS

<div class="table-wrap">

| Target        | Runtime              | Output            | Use Case                       |
| ------------- | -------------------- | ----------------- | ------------------------------ |
| JVM           | Java Virtual Machine | `.class` bytecode | Server, Android, existing Java |
| Kotlin/Native | LLVM                 | Native binaries   | iOS, macOS, Linux, embedded    |
| Kotlin/JS     | JavaScript engines   | `.js` / IR        | Frontend, Node.js              |

</div>

All three targets share the same language syntax and standard library. Platform-specific APIs are
Accessed through `expect`/`actual` declarations.

```kotlin
// Common code (shared across all targets)
expect fun platformName(): String

fun greet() = "Hello from ${platformName()}"
```

```kotlin
// JVM actual
actual fun platformName(): String = "JVM ${System.getProperty("java.version")}"
```

```kotlin
// Native actual
actual fun platformName(): String = "Kotlin/Native"
```

### When to Use Each Target

- **JVM**: Default choice. Leverages the mature JVM ecosystem, garbage collector, and existing Java
  libraries. Android uses the JVM target (with ART/Dalvik as the runtime).
- **Kotlin/Native**: Required for iOS targets. No garbage collector -- uses reference counting with
  an automated cycle collector. Interop with C/Objective-C/Swift via cinterop.
- **Kotlin/JS**: Use [Kotlin Multiplatform](/glossary/) with Compose Multiplatform or when sharing logic between
  backend and browser. IR compiler produces optimizable JavaScript.

## Installation

### SDKMAN (recommended)

```bash
curl -s "https://get.sdkman.io" | bash
source "$HOME/.sdkman/bin/sdkman-init.sh"
sdk install kotlin
```

### Homebrew (macOS)

```bash
brew install kotlin
```

### Verify Installation

```bash
kotlin -version
## Kotlin version 2.1.0-release (JRE 21.0.2+13)
kotlinc -version
## info: kotlinc-jvm 2.1.0 (JRE 21.0.2+13)
```

### Kotlin Playground

The [Kotlin Playground](https://play.kotlinlang.org) provides an in-browser editor with JVM,
JavaScript, and Kotlin/Native targets. Useful for quick experimentation without a local setup.

## Hello World

```kotlin
fun main() {
    println("Hello, World!")
}
```

Compile and run:

```bash
kotlinc hello.kt -include-runtime -d hello.jar
java -jar hello.jar
```

Or run directly:

```bash
kotlin hello.kt
```

## Kotlin Koans

The [Kotlin Koans](https://play.kotlinlang.org/koans/overview) are a series of interactive exercises
Covering syntax features from basic to advanced. Each koan is a failing test that you fix by
Implementing the correct Kotlin code.

## Build Tools

### Gradle with Kotlin DSL (standard)

```kotlin
plugins {
    kotlin("jvm") version "2.1.0"
}

repositories {
    mavenCentral()
}

dependencies {
    testImplementation(kotlin("test"))
}

tasks.test {
    useJUnitPlatform()
}
```

### Maven

```xml
<dependency>
    <groupId>org.jetbrains.kotlin</groupId>
    <artifactId>kotlin-stdlib</artifactId>
    <version>2.1.0</version>
</dependency>
```

## Language Version and Compatibility

Kotlin uses a **stable backward compatibility** policy. Code compiled with Kotlin 1.x will run on
Future 1.x releases without recompilation. Major version bumps (rare) may break compatibility.

```kotlin
// build.gradle.kts
kotlin {
    compilerOptions {
        languageVersion.set(org.jetbrains.kotlin.gradle.dsl.KotlinVersion.KOTLIN_2_0)
        apiVersion.set(org.jetbrains.kotlin.gradle.dsl.KotlinVersion.KOTLIN_2_0)
    }
}
```

- `languageVersion`: Language features available to the compiler.
- `apiVersion`: API surface available at runtime (must be &lt;= `languageVersion`).

## Intuition

**Kotlin is a modern JVM language that fixes Java's pain points:** Null safety, data classes, extension functions, and coroutines address common Java complaints while maintaining full Java interoperability. Kotlin is now the preferred language for Android development.

**Why it matters:** Kotlin's conciseness and safety features reduce boilerplate and prevent common bugs, making development faster and code more reliable.

**The key insight:** Kotlin's null safety system (nullable vs non-nullable types) eliminates the billion-dollar mistake of null pointer exceptions at compile time.

## Common Pitfalls

- \*\* Mixing JVM and Native targets in the same module without Kotlin Multiplatform. Use KMP
  explicitly or keep targets in separate modules.
- \*_ Assuming Kotlin/JS has the same runtime characteristics as JVM. No `java._` packages,
  different concurrency model, different performance profile.
- \*\* Using `kotlinc` directly for production builds. Always use Gradle or Maven for dependency
  management, incremental compilation, and reproducible builds.

<Citations sources={[
  {title="Kotlin in Action", author="Jemerov and Isakova", year="2017", type="book"},
  {title="Kotlin Programming: The Big Nerd Ranch Guide", author="Acido and Phillips", year="2018", type="book"},
]} />

## Cross-References

- **[Site Home](../../):** Main landing page for kotlin notes.
- **Practice:** Practice problems for revision.

## Related in this track

- [About This Site](/about/)
- [Before You Begin: What Kotlin Assumes You Know](/before-you-begin/)
- [Complete Kotlin Programming Study Guide](/hub/)
- [Kotlin Glossary, Key Terms and Definitions](/glossary/)
