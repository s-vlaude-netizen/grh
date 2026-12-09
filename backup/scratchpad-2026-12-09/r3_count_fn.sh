count() { python3 -I - <<EOF
import os, sys
sys.path.insert(0, '$CT')
import tokenscore as ts
m = ts.measure('$P/src', shape=False)
print(f'tree: {m.tokens:,} tokens, {m.chars:,} non-whitespace characters (comments blanked), {m.files} files')
EOF
}
