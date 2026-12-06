import re
P = {
 "control":   (r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f\u200b\ufeff\ufffd]", ""),
 "hyphen":    (r"(?<=[^\W\d_])-\n[ \t]*(?=[a-zα-ω])", ""),
 "spaces":    (r"[^\S\n]+", " "),
 "blank":     (r"\n\s*\n\s*(?=\n)", "\n"),
 "teiheader": (r"(?s)<(teiHeader|note|bibl|ref)\b[^>]*?(?:/>|>.*?</\1>)", " "),
 "tags":      (r"(?s)<!--.*?-->|<\?.*?\?>|<![^>]*>|</?[A-Za-z][^<>]*>", " "),
 "entities":  (r"&(#\d+|#x[0-9A-Fa-f]+|[A-Za-z][A-Za-z0-9]*);", None),     # decoded with html.unescape
 "gutenberg": (r"(?s)\A.*?\*\*\* ?START OF TH(?:E|IS) PROJECT GUTENBERG.*?\*\*\*|\*\*\* ?END OF TH(?:E|IS) PROJECT GUTENBERG.*\Z", ""),
 "urls":      (r"\b(?:https?://|www\.)[^\s<>\"']*[^\s<>\"'.,;:!?)\]]|\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+", ""),
 "citations": (r"\[(?:\d{1,3}(?:\s*[,–-]\s*\d{1,3})*|citation needed|edit)\]", ""),
 "menus":     (r"(?m)^(?![^\n]*[.!?;·:][\"'”’)\]]*[ \t]*$)[^\n]{0,60}$\n?", ""),
 "sentence":  (r"(?:(?<=[.!?][\s\"”’)])|\A|(?<=\n))\s*([A-ZÀ-ÞΑ-Ω\"“‘(](?:[^.!?\n]|(?<=\b[A-Z])\.|(?<=\b(?:Mr|Dr|St|vs))\.|(?<=\d)\.(?=\d)){15,}?[.!?][\"”’)]?)(?=\s|\Z)", "KEEP"),
 "latin_abbr":(r"\b(C|Cn|L|M|M'|P|Q|T|Ti|Sex|A|D|Ser|Sp|App|Mam|N|K)\.(?=\s+[A-Z])", "\\1\u2024"),
 "greek_sent":(r"[^.;·\u037e\u0387\n][^.;\u037e\n]{14,}?[.;\u037e]", "KEEP"),
 "words4":    (r"^(?:\W*\b[^\W\d_][\w’'-]*\b){4,}", "KEEP"),
 "numbers":   (r"(?<![\w.])[-+−]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?:(?:[eE]|\s?×\s?10\^?)[-+−]?\d+)?(?:\s?(?:%|‰|°[CF]?|[numkMGT]?(?:m|g|s|Hz|eV|K|Pa|J|W|V|A|B)\b(?:\^-?\d+|[²³⁻¹]+)?))?", "KEEP"),
 "latex":     (r"(?s)\$\$.+?\$\$|(?<![\\$])\$(?!\s)[^$\n]+?(?<![\s\\])\$(?!\d)|\\\[.+?\\\]|\\\(.+?\\\)|\\begin\{(equation|align|gather|multline)(\*?)\}.+?\\end\{\1\2\}", "KEEP"),
 "mathlines": (r"(?m)^[^\n]*[=≤≥≈≠∑∏∫√∂∇±×÷∈∀∃→↦⊂∞][^\n]*$", "KEEP"),
 "py_lines":  (r"(?m)^[ \t]*(?:def|class|import|from|return|if|elif|else|for|while|try|except|with|@)\b[^\n]*$", "KEEP"),
 "c_lines":   (r"(?m)^[ \t]*(?:#\s*(?:include|define|if|ifdef|ifndef|endif)\b[^\n]*|[^\n]*[;{}][ \t]*(?://[^\n]*)?)$", "KEEP"),
}
