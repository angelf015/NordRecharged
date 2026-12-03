# Publishing Nord Recharged

## 0. Bump the version (optional)

After writing the CHANGELOG section and plugin change notes:

```bash
python3 scripts/release.py 1.9.0 --commit --tag
```

This updates the version references, validates the themes, creates the release
commit, and creates the annotated tag. Omit `--commit`/`--tag` to only update
files.

## 1. Build and verify

```bash
./gradlew clean buildPlugin verifyPlugin
```

The plugin distribution is generated at `build/distributions/NordRecharged-1.8.1.zip`.

## 2. Sign the plugin

Generate a signing key pair and keep it outside version control:

```bash
mkdir -p certificate
openssl req -x509 -newkey rsa:4096 \
  -keyout certificate/private.pem \
  -out certificate/chain.crt \
  -days 3650 -nodes \
  -subj "/CN=Nord Recharged/O=NeoPlus/C=ES"
```

Export the secrets and run the signing task:

```bash
export CERTIFICATE_CHAIN="$(cat certificate/chain.crt)"
export PRIVATE_KEY="$(cat certificate/private.pem)"
export PRIVATE_KEY_PASSWORD="change-me"

./gradlew signPlugin
```

The signed ZIP replaces the unsigned distribution in `build/distributions/`.

If you already have a certificate from your publisher account, use that
chain/key instead of generating a new one.

## 3. Automated release workflow

`.github/workflows/release.yml` runs on `v*` tags and can be started manually.
Configure these repository secrets to enable signing and publishing:

- `CERTIFICATE_CHAIN`
- `PRIVATE_KEY`
- `PRIVATE_KEY_PASSWORD`
- `PUBLISH_TOKEN`

If the secrets are missing, the workflow still builds, verifies, and uploads
the unsigned ZIP and contrast report for manual publishing.

## 4. Publish

The first publication must be uploaded manually from your JetBrains Account
at <https://plugins.jetbrains.com/>. After the plugin page exists, later
versions can be published with Gradle:

```bash
export PUBLISH_TOKEN="perm:..."
./gradlew publishPlugin
```

`publishPlugin` runs `signPlugin` automatically.

## Notes

- Never commit certificates, private keys, or tokens.
- `certificate/`, `*.pem`, `*.jks`, `*.keystore`, and `.env` are ignored.
- Plugins distributed outside JetBrains Marketplace should also be signed.
