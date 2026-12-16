# Installation

## Requirements

- Python 3.10 or newer (`python --version`)
- git
- [just](https://just.systems), a small command runner we use for common tasks

### Installing `just`

Pick the one that matches your system (full list: https://just.systems/man/en/installation.html):

```bash
brew install just              # macOS / Linux with Homebrew
winget install --id Casey.Just # Windows
scoop install just             # Windows (Scoop)
cargo install just             # any OS with Rust installed
```

Check it worked: `just --version`

## Steps

1. Fork this repository, then clone your fork:

   ```bash
   git clone https://github.com/<your-username>/notenest.git
   cd notenest
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Windows: .venv\Scripts\activate
   ```

3. Install dependencies (runtime and development tools):

   ```bash
   just install
   ```

4. Copy the sample environment file:

   ```bash
   cp .env.example .env           # Windows: copy .env.example .env
   ```

5. Start the development server:

   ```bash
   just run
   ```

6. Open http://localhost:8000/docs (API docs) or http://localhost:8000/ui (small web page).
   Stop the server with Ctrl+C.

## Running the checks

```bash
just test     # run the tests
just check    # lint + format check + tests (what CI runs)
just --list   # see every available command
```

## Codemap
Make sure you have node and npm installed, check by doing
```bash
node -v
npm -v
```

Install codemap
```bash
npm install -g codemap-ui
```

Once installed, simply type

```bash
codemap
```
