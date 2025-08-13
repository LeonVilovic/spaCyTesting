# pip install -U spacy
# python -m spacy download en_core_web_sm
# python -m spacy download xx_ent_wiki_sm
import spacy

# Load English tokenizer, tagger, parser and NER
# nlp = spacy.load("en_core_web_sm")
# Load multilingual model (includes Serbian)
nlp = spacy.load("xx_ent_wiki_sm")

# Example Serbian text
text = ("Kada je Sebastian Thrun počeo da radi na automobilima bez vozača "
        "u Google-u 2007. godine, malo ljudi van kompanije ga je shvatalo "
        "ozbiljno. „Mogu da vam kažem da su vrlo visoki direktori velikih "
        "američkih automobilskih kompanija stiskali moju ruku i okretali se "
        "jer nisam bio vredan razgovora,“ rekao je Thrun u intervjuu ove "
        "nedelje. Sebastian Thrun je dobra osoba. Sebastian Thrunova genetska" 
        "predispozicija je povećala šansu da bude alkoholičar")
# Process text
doc = nlp(text)

# Analyze syntax (POS tags will be less accurate than for English)
#print("Noun phrases:", [chunk.text for chunk in doc.noun_chunks])
#print("Verbs:", [token.lemma_ for token in doc if token.pos_ == "VERB"])

# Named entities
for entity in doc.ents:
    print(entity.text, entity.label_)

