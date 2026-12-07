plugins {
    id("java")
    id("org.jetbrains.intellij") version "1.17.3"
}

group = "com.nordrecharged"
version = "1.9.0"

val platformVersion = providers.gradleProperty("platformVersion").orElse("2023.3")

repositories {
    mavenCentral()
}

sourceSets {
    main {
        resources {
            srcDirs("resources")
        }
    }
}

intellij {
    version.set(platformVersion)
    type.set("IC")
    plugins.set(listOf())
}

tasks {
    signPlugin {
        certificateChain.set(providers.environmentVariable("CERTIFICATE_CHAIN"))
        privateKey.set(providers.environmentVariable("PRIVATE_KEY"))
        password.set(providers.environmentVariable("PRIVATE_KEY_PASSWORD"))
    }

    publishPlugin {
        token.set(providers.environmentVariable("PUBLISH_TOKEN"))
    }

    patchPluginXml {
        sinceBuild.set("233")
        untilBuild.set("263.*")
    }

    buildSearchableOptions {
        enabled = false
    }
}

java {
    sourceCompatibility = JavaVersion.VERSION_17
    targetCompatibility = JavaVersion.VERSION_17
}
