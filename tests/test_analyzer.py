from wordcounter.analyzer import analyze, syllables
def test_counts_text_structure():
    r=analyze("Hello world. Hello again!\n\nNew paragraph.")
    assert (r["words"],r["sentences"],r["paragraphs"])==(6,3,2)
    assert r["top_words"][0]==("hello",2)
def test_empty_text_is_safe():
    assert analyze("")["lexical_diversity"]==0
def test_syllables_never_zero():
    assert syllables("rhythm")>=1
