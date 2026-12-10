plugins {
    id("java")
    id("org.jetbrains.intellij.platform") version "2.20.1"
}

group = "com.nordrecharged"
version = "2.1.0"

val platformVersion = providers.gradleProperty("platformVersion").orElse("2023.3")
val platformType = providers.gradleProperty("platformType").orElse(
    platformVersion.map { version ->
        // IntelliJ IDEA Community is no longer published from 2025.3 onward.
        if (version.startsWith("2023.") || version.startsWith("2024.")) "IC" else "IU"
    }
)

repositories {
    mavenCentral()
    intellijPlatform {
        defaultRepositories()
    }
}

sourceSets {
    main {
        resources {
            srcDirs("resources")
        }
    }
}

dependencies {
    intellijPlatform {
        create(platformType, platformVersion)
    }
}

intellijPlatform {
    buildSearchableOptions = false
    instrumentCode = true

    pluginConfiguration {
        ideaVersion {
            sinceBuild = "233"
            untilBuild = "263.*"
        }
    }

    signing {
        certificateChain = providers.environmentVariable("CERTIFICATE_CHAIN")
        privateKey = providers.environmentVariable("PRIVATE_KEY")
        password = providers.environmentVariable("PRIVATE_KEY_PASSWORD")
    }

    publishing {
        token = providers.environmentVariable("PUBLISH_TOKEN")
    }

    pluginVerification {
        ides {
            current()
        }
    }
}

tasks.named("build") {
    dependsOn(tasks.named("buildPlugin"))
}

java {
    sourceCompatibility = JavaVersion.VERSION_17
    targetCompatibility = JavaVersion.VERSION_17
}
