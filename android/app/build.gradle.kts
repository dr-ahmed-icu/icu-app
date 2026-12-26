plugins { id("com.android.application") }

// the web app is the source of truth: its build id is the APK's version name.
// version.json is JSON, so it is read as JSON; Properties.load on it silently
// returned nothing and shipped every earlier APK with versionName "0".
val webVersion: String = run {
    val f = rootProject.projectDir.parentFile.resolve("version.json")
    if (f.exists()) {
        Regex("\"version\"\\s*:\\s*\"([^\"]+)\"")
            .find(f.readText())?.groupValues?.get(1)?.trim() ?: "0"
    } else "0"
}
val gitCount: Int = try {
    providers.exec { commandLine("git", "rev-list", "--count", "HEAD") }
        .standardOutput.asText.get().trim().toInt()
} catch (e: Exception) { 1 }

android {
    namespace = "icu.drugguide.app"
    compileSdk = 34

    defaultConfig {
        applicationId = "icu.drugguide.app"
        minSdk = 23
        targetSdk = 34
        versionCode = gitCount
        versionName = webVersion
    }

    signingConfigs {
        create("release") {
            val path = System.getenv("ANDROID_KEYSTORE_PATH")
            if (!path.isNullOrEmpty() && file(path).exists()) {
                storeFile = file(path)
                storePassword = System.getenv("ANDROID_KEYSTORE_PASSWORD")
                keyAlias = System.getenv("ANDROID_KEY_ALIAS")
                keyPassword = System.getenv("ANDROID_KEY_PASSWORD")
            }
        }
    }

    buildTypes {
        getByName("release") {
            isMinifyEnabled = false
            isShrinkResources = false
            val path = System.getenv("ANDROID_KEYSTORE_PATH")
            if (!path.isNullOrEmpty() && file(path).exists()) {
                signingConfig = signingConfigs.getByName("release")
            }
        }
        getByName("debug") {
            applicationIdSuffix = ".debug"
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
}

dependencies {
    implementation("androidx.webkit:webkit:1.11.0")
}

// bundle the whole site inside the APK: index.html, the build's bundle, assets/, data/, icons/
val copyWeb by tasks.registering(Copy::class) {
    from(rootProject.projectDir.parentFile) {
        include("index.html", "sw.js", "version.json", "manifest.webmanifest", "app.*.js")
        include("coverage.json")
        include("assets/**", "data/**", "icons/**", "img/**")
        exclude("**/*.map")
    }
    into(layout.projectDirectory.dir("src/main/assets/www"))
}
tasks.named("preBuild") { dependsOn(copyWeb) }
