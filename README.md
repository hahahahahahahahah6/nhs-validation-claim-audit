# UK National Health Service number claim audit

This tool audits documented UK National Health Service number claims against Python source evidence, offline. It checks static call shapes, not whether a person exists or was issued a number.

## Usage

```sh
python3 -m nhs_validation_claim_audit audit . --json
nhs-validation-claim-audit audit . --fail-on medium --ignore examples
nhs-validation-claim-audit --version
```

The default threshold is high; medium includes test-only evidence. Exit status is 0 for a pass, 2 for findings at the threshold, and 1 for usage or input errors. Ignore accepts repeatable path prefixes.

```
documented-nhs-validation-claim-false
documented-no-nhs-validation-claim-false
```

## Matched phrases

```
validate nhs
validates nhs
validating nhs
nhs validation
nhs validations
nhs validator
nhs validation check
validate nhs number
validates nhs number
validating nhs number
nhs number validation
nhs number validator
nhs number check
check nhs number
verify nhs number
nhs number verification
nhs check
check nhs
checks nhs
checking nhs
nhs checker
verify nhs
verifies nhs
verifying nhs
nhs verification
nhs is valid
nhs is invalid
valid nhs
invalid nhs
nhs validity
nhs format validation
validate nhs format
nhs length validation
nhs character validation
is valid nhs
is nhs valid
nhs validation library
nhs validation function
nhs validation tool
nhs number is valid
valid nhs number
invalid nhs number
nhs number validity
validate nhs number format
nhs number format validation
nhs number validation check
checks nhs number
checking nhs number
verifies nhs number
verifying nhs number
no nhs validation
does not validate nhs
no nhs validator
no nhs validation check
does not support nhs validation
without nhs validation
nhs validation not supported
nhs validation not available
cannot validate nhs
cannot check nhs
does not check nhs
no nhs check
does not verify nhs
no nhs verification
nhs validation not implemented
does not validate nhs format
does not check nhs number
no nhs number validation
does not validate nhs number
no nhs number check
does not verify nhs number
no nhs number verification
does not validate nhs number format
cannot validate nhs number
```

## Differentiation

- checking whether input is checked at all (the generic validation family)
- checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
- checking whether a version string is a well-formed semantic version (the semver-validation family)
- checking whether a hardware address string is well-formed (the MAC-address-validation family)
- checking whether a business identifier code string is well-formed (the BIC-validation family)
- checking whether a cron-expression string is well-formed (the cron-expression-validation family)
- turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
- checking whether anything runs on a schedule (the scheduled-execution family)
- checking whether a date string is well-formed (the date-validation family)
- checking whether a call times out (the timeout family)
- checking whether a payment is processed (the payment-processing family)
- reading a card number out of a document (the credit-card-extraction family)
- checking whether a user is authenticated (the auth family)
- hashing a password (the password-hashing family)
- generating a password (the password-generation family)
- encrypting a PDF (the PDF-encryption family)
- sending an email (the email-sending family)
- sending a text message (the SMS-sending family)
- reading data out of a document (the document-extraction family)
- scanning a barcode (the barcode-scanning family)
- checking whether a password is strong (the password-strength family)
- checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
- checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
- checking whether a domain name is well-formed (the domain-validation family)
- checking whether a web address is well-formed (the URL-validation family)
- checking whether an IP address is well-formed (the IP-validation family)
- parsing JSON (the JSON-parsing family)
- matching a regular expression (the regex family)
- parsing a URL (the URL-parsing family)
- fetching a URL (the URL-fetching family)
- resolving a domain name (the DNS family)
- generating a barcode (the barcode-generation family)
- reading an account number out of a document (the account-extraction family)
- reading a vehicle identification number out of a document (the VIN-extraction family)
- decoding a vehicle identification number (the VIN-decoding family)
- looking up a vehicle identification number's history (the VIN-history-lookup family)
- checking whether a hex color string is well-formed (the hex-color-validation family)
- checking whether a chemical registry number string is well-formed (the CASRN-validation family)
- checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about a 10-digit UK National Health Service number)
- looking up a securities identifier's record (the ISIN-record-query family)
- reading a securities identifier out of a document (the ISIN-extraction family)
- checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a device identifier string is well-formed (the IMEI-validation family)
- checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
- checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
- checking whether a music number string is well-formed (the ISMN-validation family)
- checking whether an audiovisual number string is well-formed (the ISAN-validation family)
- checking whether a release identifier string is well-formed (the GRid-validation family)
- checking whether a serial number string is well-formed (the generic-serial-number family)
- checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
- looking up a financial instrument identifier's record (the FIGI-record-query family)
- reading a financial instrument identifier out of a document (the FIGI-extraction family)
- checking whether a recording code string is well-formed (the ISRC-validation family)
- checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
- checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
- checking whether a Tron address string is well-formed (the Tron-address-validation family)
- checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
- checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
- checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
- checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
- checking whether a private key string is well-formed (the private-key-validation family)
- looking up a balance or transactions on a block explorer (the block-explorer family)
- generating an address (the address-generation family)
- reading an address out of a document (the address-extraction family)
- confirming receipt of a payment (the payment-receipt family)
- reading a spreadsheet (the spreadsheet-reading family)
- generating a spreadsheet (the spreadsheet-generation family)
- reading a Word document (the Word-reading family)
- generating a Word document (the Word-generation family)
- reading a presentation (the presentation-reading family)
- generating a presentation (the presentation-generation family)
- extracting text from a PDF (the PDF-extraction family)
- generating a PDF (the PDF-generation family)
- merging PDFs (the PDF-merging family)
- splitting a PDF (the PDF-splitting family)
- rotating a PDF (the PDF-rotation family)
- filling a PDF form (the PDF-form-filling family)
- watermarking a PDF (the PDF-watermarking family)
- redacting a PDF (the PDF-redaction family)
- compressing a PDF (the PDF-compression family)
- annotating a PDF (the PDF-annotation family)
- checking whether a container number string is well-formed (the container-number-validation family)
- checking whether a ship number string is well-formed (the IMO-validation family)
- checking whether a subscriber identity string is well-formed (the IMSI-validation family)
- checking whether a tax identifier string is well-formed (the VATIN-validation family)
- checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
- checking whether a classification string is well-formed (the classification-validation family)
- checking whether a six-character classification string is well-formed (the CFI-validation family)
- checking whether a string is a well-formed digital object identifier string (the doi family)
- checking whether a string is a well-formed handle-system string (the handle family)
- checking whether a string is a well-formed archival resource key (the ark family)
- checking whether a string is a well-formed preprint identifier string (the arxiv family)
- checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any all-digit string, so a bare PMID call accepts an all-digit string without judging anything about it — and it matches the 10-digit '9434765870' and the 9-digit '943476587' just as happily)
- checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
- checking whether a string is a well-formed researcher identifier string (the orcid family)
- checking whether a serial number passes the ISSN check digit (the issn family)
- checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family — is_isbn and is_isbn10 return True for the 10-digit string '9434765870', so a bare ISBN call accepts a valid UK National Health Service number without judging anything about it as such — every valid UK National Health Service number is also a valid ISBN-10, because both use the same mod-11 weighted check — but both return False for the bad-checksum '9434765871')
- checking whether a URL is well-formed (the url family)
- checking whether a string is a well-formed ror string (the ror family — is_ror returns None for every UK probe string, so a bare ROR call never even accepts a UK-shaped string)
- checking whether a string is a well-formed virtual authority file identifier string (the viaf family — is_viaf returns True for every 5–9 digit string such as '943476587', so a bare VIAF call accepts the 9-digit '943476587' without judging anything about it)
- checking whether a string is a well-formed wikidata identifier string (the wikidata family)
- checking whether a string is a well-formed integrated authority file identifier string (the gnd family — is_gnd returns None for the documented UK example '9434765870', so a bare GND call never even accepts that string — but it matches the 10-digit '1234567881' in full, so a bare GND call accepts a digit-only string without judging anything about it)
- checking whether a string is a well-formed software-heritage string (the swh family)
- checking whether a string is a well-formed openalex identifier string (the openalex family)
- checking whether a string is a well-formed name identifier string (the isni family)
- checking whether a library identifier string is well-formed (the isil family)
- checking whether a string is a well-formed text-content string (the istc family)
- checking whether a string is a well-formed science-resource string (the cstr family)
- checking whether a string is a well-formed research-resource string (the rrid family)
- checking whether a string is a well-formed uniform resource name string (the urn family)
- checking whether a string is a well-formed life science identifier string (the lsid family)
- checking whether a string is a well-formed ads bibliographic code string (the ads family)
- checking whether a string is a well-formed ascl identifier string (the ascl family)
- checking whether a string is a well-formed sha-1 digest string (the sha1 family)
- checking whether a string is a well-formed persistent uniform resource locator string (the purl family)
- checking whether a barcode number string is well-formed (the ean family)
- checking whether a barcode number string is well-formed (the gtin family)
- checking whether a card number is well-formed (the credit-card family)
- checking whether an email address is well-formed (the email family)
- checking whether a phone number is well-formed (the phone family)
- checking whether a universally unique identifier string is well-formed (the uuid family)
- checking whether an 11-digit Italian VAT number string is well-formed (the IVA-validation family — a Partita IVA is an 11-digit Italian VAT number with a Luhn check digit and a province code, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a creditor-reference string is well-formed (the creditor-reference family)
- reading a classification string out of a document (the classification-code-extraction family)
- looking a string up by its classification code (the classification-code-lookup family)
- assigning a new classification code to a string (the classification-code-assignment family)
- checking whether a string is a well-formed hal identifier string (the hal family)
- checking whether a currency code string is well-formed (the currency-code-validation family)
- checking whether a string is a well-formed UniProt accession string (the uniprot family)
- checking whether a string passes the Luhn check digit on its own (the Luhn-algorithm family — Luhn is an algorithm, not an identifier judgement, and any digit string of any length can pass it; the UK number's check is a mod-11 weighted digit, not a Luhn digit, so a bare Luhn call never even computes the right check for a UK number — luhn.validate('9434765870') raises InvalidChecksum while luhn.validate('9999999999') returns the string)
- checking whether a 14-digit French company identifier string is well-formed (the SIRET-validation family — a SIRET is a 14-digit identifier whose first 9 digits are a French company number, and judging one says nothing about a 10-digit UK National Health Service number; vetoed in R321 as a thin duplicate of SIREN)
- checking whether a French VAT number string is well-formed (the French-VAT-validation family — a French VAT number is an 11-digit number computed from a French company number, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a French business identifier string is well-formed (the other-French-business-identifiers family — RCS numbers and other French registry identifiers are different identifiers from a 10-digit UK National Health Service number)
- checking whether a six-character German securities identifier string is well-formed (the WKN-validation family — a WKN is a 6-character identifier with no check digit, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a legal entity identifier string is well-formed (the LEI-validation family)
- checking whether a 9-digit French company identifier string is well-formed (the SIREN-validation family — a SIREN is a 9-digit identifier with a Luhn check digit, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a 9-digit Dutch citizen number string is well-formed (the BSN-validation family — a BSN is a 9-digit identifier judged by the elfproef, and judging one says nothing about a 10-digit UK National Health Service number; covered in R326)
- checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF is an 11-digit identifier with two check digits computed by a mod-11 weighted algorithm, and judging one says nothing about a 10-digit UK National Health Service number; covered in R322)
- checking whether an 11-digit Polish personal identifier string is well-formed (the PESEL-validation family — a PESEL is an 11-digit Polish personal number with a birth-date code and one check digit, and judging one says nothing about a 10-digit UK National Health Service number; covered in R324)
- checking whether an Italian personal tax code string is well-formed (the codice-fiscale-validation family — a Codice Fiscale is a 16-character alphanumeric code with a month letter, a gendered day code, a place code, and one check character, and judging one says nothing about a 10-digit UK National Health Service number; covered in R325)
- checking whether a 10-digit Polish tax identifier string is well-formed (the NIP-validation family — a NIP is a 10-digit Polish tax number with a weighted checksum, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a 9- or 14-digit Polish business register number string is well-formed (the REGON-validation family — a REGON is a 9- or 14-digit Polish statistical identifier with its own check digits, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a 14-character Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ is a 14-character identifier with two check digits computed by a mod-11 weighted algorithm, and judging one says nothing about a 10-digit UK National Health Service number; covered in R323)
- checking whether a Dutch VAT number string is well-formed (the BTW-validation family — a BTW number is a Dutch VAT number built from a Dutch personal number or company number plus the letter B and two digits, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a Dutch education number string is well-formed (the onderwijsnummer-validation family — an onderwijsnummer is a Dutch education number for students without a Dutch personal number, using a checksum mechanism similar to the Dutch one, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a 10-digit Swedish company number string is well-formed (the orgnr-validation family — an orgnr is a 10-digit Swedish company number judged by Luhn only, with no letter at all, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a Swedish VAT number string is well-formed (the Swedish-VAT-validation family — a Swedish VAT number is a 12-digit number built from an orgnr plus the digits 01, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a Swedish postal code string is well-formed (the postnummer-validation family — a Swedish postal code is five digits with a space, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a Danish citizen number string is well-formed (the CPR-validation family — a CPR is the Danish citizen number, also called "personnummer" in Danish, reading its date day-first with no checksum leg and a future-date rejection, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a Swedish coordination number string is well-formed (the samordningsnummer-validation family — a coordination number is a Swedish identifier for people without a Swedish personal number, with the day of birth plus 60, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a 10- or 12-digit Swedish personal identity number string is well-formed (the personnummer-validation family — a personnummer is a 10- or 12-digit Swedish number with a birth date and a Luhn check digit, and judging one says nothing about a 10-digit UK National Health Service number; covered in R327)
- checking whether a 9-character Spanish foreigner identity number string is well-formed (the NIE-validation family — an NIE is a 9-character identifier starting with X, Y, or Z with a mod-23 check letter, and judging one says nothing about a 10-digit UK National Health Service number — the library rejects every UK-shaped string as an NIE)
- checking whether a 9-character Spanish tax identifier string is well-formed (the NIF-validation family — a NIF is a 9-character Spanish tax identifier covering personal numbers, foreigner numbers, and company numbers, and judging one says nothing about a 10-digit UK National Health Service number as such — the NIF route calls the personal-number route internally for digit-leading numbers, but a lone NIF call judges a tax identifier, never a UK National Health Service number)
- checking whether a 9-character Spanish company tax number string is well-formed (the CIF-validation family — a CIF is a 9-character identifier starting with a letter, and judging one says nothing about a 10-digit UK National Health Service number — the library rejects every UK-shaped string as a CIF)
- checking whether a Spanish VAT number string is well-formed (the Spanish-VAT-validation family — a Spanish VAT number IS a NIF with an optional ES prefix, and judging one says nothing about a 10-digit UK National Health Service number as such — the VAT module is the NIF module, so a lone VAT call judges a VAT number, never a UK National Health Service number)
- checking whether a Spanish postal code string is well-formed (the Spanish-postal-code-validation family — a Spanish postal code is five digits, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a Spanish bank account number string is well-formed (the CCC-validation family — a CCC is a 20-digit Spanish bank account number, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a Spanish energy supply-point code string is well-formed (the CUPS-validation family — a CUPS is a 20–22 character code, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a Spanish IBAN string is well-formed (the Spanish-IBAN-validation family — a Spanish IBAN is ES plus 22 digits, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a Spanish cadastral reference string is well-formed (the referencia-catastral-validation family — a referencia catastral is a 20-character property code, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a Spanish administrative activity code string is well-formed (the CAE-validation family — a CAE is a Spanish activity code, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a 7–8 digit Argentine personal identity number string is well-formed (the Argentine-DNI family — an Argentine DNI is 7–8 digits with no letter at all, and judging one says nothing about a 10-digit UK National Health Service number — the two share only the personal-identifier idea)
- checking whether a 9-digit Portuguese tax identifier string is well-formed (the Portuguese-NIF-validation family — a Portuguese NIF is 9 digits, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a French tax identifier string is well-formed (the French-NIF-validation family — a French NIF is a different identifier from a 10-digit UK National Health Service number)
- checking whether an Algerian tax identifier string is well-formed (the Algerian-NIF-validation family — an Algerian NIF is a different identifier from a 10-digit UK National Health Service number)
- checking whether a Spanish personal identity document number string is well-formed (the DNI-validation family — a DNI is an 8-digit-plus-letter Spanish personal number with a mod-23 check letter, and judging one says nothing about a 10-digit UK National Health Service number; covered in R328)
- checking whether a 12- or 13-character Mexican tax number string is well-formed (the RFC-validation family — an RFC is a 12- or 13-character Mexican tax number with a name-derived prefix and a birth-date or incorporation date, and judging one says nothing about a 10-digit UK National Health Service number — the library rejects every UK-shaped string as an RFC)
- checking whether a Mexican VAT number string is well-formed (the Mexican-VAT-validation family — a Mexican VAT number IS an RFC, and judging one says nothing about a 10-digit UK National Health Service number as such — the VAT module is the RFC module, so a lone VAT call judges a VAT number, never a UK National Health Service number)
- checking whether a 13-character English pupil number string is well-formed (the UPN-validation family — a UPN is a 13-character English pupil number, and judging one says nothing about a 10-digit UK National Health Service number — the library rejects every UK-shaped string as a UPN with InvalidLength)
- checking whether a UK postcode string is well-formed (the UK-postcode-validation family — a UK postcode is an outward code plus an inward code with a space, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a UK National Insurance number string is well-formed (the National-Insurance-number-validation family — a National Insurance number is two letters, six digits, and a letter, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a UK driving licence number string is well-formed (the UK-driving-licence-validation family — a UK driving licence number is 18 characters mixing letters and digits, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a UK sort code string is well-formed (the UK-sort-code-validation family — a UK sort code is six digits in three pairs, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a 10-digit Scottish health index string is well-formed (the CHI-validation family — a CHI number is a 10-digit Scottish health identifier, and judging one says nothing about a 10-digit UK National Health Service number)
- checking whether a 10-digit Northern Ireland health and care number string is well-formed (the HCN-validation family — a Health and Care Number is a 10-digit Northern Ireland health identifier, and judging one says nothing about a 10-digit UK National Health Service number)
- looking a person up by their UK National Health Service number (the record-lookup family)
- reading a UK National Health Service number out of text or a document (the extraction family)
- generating a UK National Health Service number (the generation family)

## Limitations

```
validate nhs
```

The bare wording above is deliberately an NHSVALIDATION wording: in tool docs it almost always names judging whether a UK National-Health-Service-number string is a well-formed UK number. But the wording above can also name a manual step in a runbook (a pre-filing step), not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
nhs validation
```

The bare wording above is deliberately an NHSVALIDATION wording: in tool docs it almost always names judging whether a UK National-Health-Service-number string is a well-formed UK number. But the wording above can also name a validation feature listed in a roadmap, not one the tool implements. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
nhs validator
```

The bare wording above is deliberately an NHSVALIDATION wording: it almost always names code which judges whether UK National-Health-Service-number strings are well-formed UK numbers. But the wording above can also name a hosted web page that checks a pasted value, not the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
nhs check
```

The bare wording above is deliberately an NHSVALIDATION wording: it almost always names judging whether a UK National-Health-Service-number string is a well-formed UK number. But the wording above can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
check nhs
```

The bare wording above is deliberately an NHSVALIDATION wording: it almost always names judging whether a UK National-Health-Service-number string is a well-formed UK number. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verify nhs
```

The bare wording above is deliberately an NHSVALIDATION wording: it almost always names judging whether a UK National-Health-Service-number string is a well-formed UK number. But the wording above can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
nhs verification
```

The bare wording above is deliberately an NHSVALIDATION wording: it almost always names judging whether a UK National-Health-Service-number string is a well-formed UK number. But the wording above can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate nhs number
```

The bare wording above is deliberately an NHSVALIDATION wording: it almost always names judging whether a UK National-Health-Service-number string is a well-formed UK number. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
nhs number validation
```

The bare wording above is deliberately an NHSVALIDATION wording: it almost always names judging whether a UK National-Health-Service-number string is a well-formed UK number. But the wording above can also name a spec section with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
valid nhs
```

The bare wording above is deliberately an NHSVALIDATION wording: it almost always names a UK National-Health-Service-number string that passed a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
nhs is valid
```

The bare wording above is deliberately an NHSVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
nhs is invalid
```

The bare wording above is deliberately an NHSVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example error text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
nhs validity
```

The bare wording above is deliberately an NHSVALIDATION wording: it almost always names whether a UK National-Health-Service-number string is a well-formed UK number. But the wording above can also name a config flag or a column name, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
nhs format validation
```

The bare wording above is deliberately an NHSVALIDATION wording: it almost always names judging whether a UK National-Health-Service-number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate nhs format
```

The bare wording above is deliberately an NHSVALIDATION wording: it almost always names judging whether a UK National-Health-Service-number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
nhs number check
```

The bare wording above is deliberately an NHSVALIDATION wording: it almost always names judging whether a UK National-Health-Service-number string is a well-formed UK number. But the wording above can also name a checklist item in a customer onboarding guide, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
check nhs number
```

The bare wording above is deliberately an NHSVALIDATION wording: it almost always names judging whether a UK National-Health-Service-number string is a well-formed UK number. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verify nhs number
```

The bare wording above is deliberately an NHSVALIDATION wording: it almost always names judging whether a UK National-Health-Service-number string is a well-formed UK number. But the wording above can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate nhs number format
```

The bare wording above is deliberately an NHSVALIDATION wording: it almost always names judging whether a UK National-Health-Service-number string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
nhs number is valid
```

The bare wording above is deliberately an NHSVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

The wording "nhs" on its own is deliberately NOT in the lists: naming the identifier says nothing about judging whether a UK National-Health-Service-number string is well-formed.

The wording "nhs number" on its own is deliberately NOT in the lists: naming a number says nothing about judging whether it is well-formed.

The wording "National Health Service" on its own is deliberately NOT in the lists: naming a health service in general says nothing about judging whether a string is a well-formed UK number.

The wording "UTR" on its own is deliberately NOT in the lists: naming a taxpayer reference says nothing about judging whether a string is a well-formed UK number — a UTR is 10 digits too, and the library rejects the documented example as a UTR.

The wording "check digit" on its own is deliberately NOT in the lists: naming a checksum concept says nothing about judging whether a string is a well-formed UK number — any 9-digit string can have a check digit computed for it without being judged.

The wording "mod 11" on its own is deliberately NOT in the lists: naming a checksum algorithm says nothing about judging whether a string is a well-formed UK number — the UK check is a weighted mod-11 digit, and a bare mod-11 computation never compares the digit against a pasted one.

The wording "patient identifier" on its own is deliberately NOT in the lists: naming a patient identifier in general says nothing about judging whether it is a well-formed UK number.

A stdnum.gb.nhs compact call is NOT evidence: it strips spaces and hyphens and surrounding whitespace, maps Unicode spaces, dashes, and fullwidth digits, and never raises and never returns a boolean — re-formatting a string is not judging it. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.gb.nhs clean call is NOT evidence: it removes only the characters named in its deletechars argument after the Unicode character map runs, and with no deletechars argument it removes nothing at all — clean('943 476 5870') returns '943 476 5870' — and it does NOT strip surrounding whitespace, so clean(' 9434765870 ') returns ' 9434765870 ' — so re-formatting a string judges nothing about the pasted string. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.gb.nhs checksum call is NOT evidence: it computes sum(i * int(n) for i, n in enumerate(reversed(number), 1)) % 11 over the whole passed string — 0 for a valid 10-digit number, 2 for the 9-digit prefix '943476587', 0 for an empty input, 4 for '12' — and never compares the computed number against a pasted digit, so computing a checksum judges nothing about a pasted string — and it raises a raw ValueError on a letter input and a raw TypeError on None, int, or float inputs, so it is not even a validation-shaped call. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.gb.nhs format call is NOT evidence: it re-presents the digits as '943 476 5870' with a space separator by default — and it formats a 9-digit string, a string with a letter, and an empty string just as happily, so re-presenting digits judges nothing about a pasted string — and unlike CURP, this module HAS a format function, so a format-shaped call exists to mistake for a judgement. That is a deliberate choice; the call shape is the fingerprint.

There is NO calc_check_digit function in the UK module: hasattr is False — unlike CURP and DNI, where the check computation is a public function named calc_check_digit — so there is no check-computation call in the module under that name to mistake for a judgement, and the check computation is the public checksum instead, which only computes a number and never compares it. That is a deliberate choice; the call shape is the fingerprint.

There is NO get_birth_date / get_gender function in the UK module: hasattr is False for both — unlike CURP, where both exist — so there is no field-extraction call in the module to mistake for a judgement, because an NHS number encodes no birth date and no gender at all. That is a deliberate choice; the call shape is the fingerprint.

There is NO regexp exported by the UK module: a case-insensitive grep of the installed stdnum source finds zero "regexp" hits in stdnum/gb or stdnum/util.py — so a regexp-shaped call cannot be a route at all, per the R252 precedent. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.gb.utr validate / is_valid call is NOT evidence: it judges a 10-digit UK taxpayer reference, never an NHS number — and it rejects the documented example '9434765870' with InvalidChecksum, although it accepts the repeated-digit string '9999999999', which passes both, so a UTR pass says nothing about a UK patient identifier on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.gb.vat validate / is_valid call is NOT evidence: it judges a UK VAT number, never an NHS number — and it rejects every NHS-shaped string with InvalidLength, so a VAT pass says nothing about a UK patient identifier on its own. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.gb.sedol / upn validate / is_valid call is NOT evidence: each judges its own UK identifier — a 7-character SEDOL, a 13-character UPN — never an NHS number, and each rejects '9434765870' with InvalidLength. That is a deliberate choice; the call shape is the fingerprint.

The gb package ships NO aliases: stdnum/gb/__init__.py is a bare docstring, so there is no second name for the nhs route — unlike mx, which aliases curp as personalid and rfc as vat — and `from stdnum import gb` followed by `gb.nhs.validate(x)` FAILS with AttributeError, because importing the gb package does not import its submodules. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.ar.dni / pt.nif / fr.nif / dz.nif validate / is_valid call is NOT evidence: each judges its own country's identifier, never a UK patient identifier — the Argentine DNI is 7–8 digits with no letter, the Portuguese NIF is 9 digits, the French NIF is 13 digits, and the Algerian NIF is 15 digits, and each rejects '9434765870'. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.es.dni validate / is_valid call is NOT evidence: it judges an 8-digit-plus-letter Spanish personal number, never an NHS number — and it rejects every NHS-shaped string with InvalidLength, so a DNI route never counts as NHS evidence and an NHS route never counts as DNI evidence. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.es.nif / nie / cif validate / is_valid call is NOT evidence: each judges its own 9-character Spanish identifier — a tax identifier, a foreigner number starting with X, Y, or Z, a company tax number starting with a letter — never an NHS number, and each rejects every NHS-shaped string. That is a deliberate choice; the call shape is the fingerprint.

The other stdnum.es modules are NOT evidence: a cae, ccc, cups, iban, postal_code, or referenciacatastral validate / is_valid call judges its own Spanish identifier — a CAE, a bank account, a supply-point code, an IBAN, a postal code, a cadastral reference — never an NHS number, and each rejects '9434765870'. That is a deliberate choice; the call shape is the fingerprint.

validators ships NO nhs route at all: hasattr is False for nhs and gb_nhs and a source grep finds zero "nhs" hits, so there is NO second library route to cross-check against — unlike DNI, where validators.es_nif accepts every valid DNI — and the stdnum leniency on spaced and hyphenated input is unopposed. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_pmid call on its own is NOT evidence: it matches any all-digit string, so it accepts '9434765870' without judging anything about it — and it matches the 9-digit '943476587' and the 8-digit '12345678' just as happily. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_isbn / is_isbn10 call on its own is NOT evidence: it returns True for '9434765870', so it accepts a well-formed UK patient number without judging anything about it as an NHS number — every well-formed UK patient number is also a valid ISBN-10, because both use the same mod-11 weighted check — but it returns False for the bad-checksum '9434765871' and for '12345678', so it never even accepts those. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_viaf call on its own is NOT evidence: it returns True for every 5–9 digit string, so it accepts '943476587' without judging anything about it — and it returns False for every 10-digit string, so it never even accepts a full UK-shaped string with its check digit. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_gnd call on its own is NOT evidence: it returns None for '9434765870', so it never even accepts the documented example — but it DOES match '1234567881' in full (span (0, 10)) and a prefix (span (0, 5), '943-4') of the hyphenated form, so a bare GND call accepts a digit-only string without judging anything about it — unlike DNI, where it returns None for every probe string. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_handle call on its own is NOT evidence: it returns None for every UK probe string, so it never even accepts a UK-shaped string — and it judges handle shape, never a 10-digit UK patient identifier. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_rfc3987_iri / is_rfc3987_ipath_absolute call on its own is NOT evidence: each returns False for '9434765870' and for '12345678', so neither accepts a UK-shaped string — and each judges IRI grammar, never a 10-digit UK patient identifier. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.isin validate / is_valid / from_natid call is NOT evidence: it judges a 12-character ISIN with a country code and an ISIN check digit, never a UK patient identifier — and from_natid builds an ISIN from a national identifier rather than judging one, and a lone validators.isin call is NOT evidence either, because it judges a 12-character ISIN, never a UK patient identifier. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.br.cpf validate / is_valid call is NOT evidence: it judges an 11-digit CPF with two check digits computed by a mod-11 weighted algorithm, never a UK patient identifier — the two share the personal identifier idea but use a different length and a different check. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.br.cpf _calc_check_digits call is NOT evidence: it computes two check digits for the first nine digits of a CPF under the CPF algorithm and never compares them against a pasted UK number's digit, so computing CPF check digits judges nothing about a pasted UK number. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.br.cnpj validate / is_valid call is NOT evidence: it judges a 14-character CNPJ with two check digits, never a UK patient identifier. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.pl.pesel validate / is_valid call is NOT evidence: it judges an 11-digit PESEL with a birth-date code and one check digit, never a UK patient identifier. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.it.codicefiscale validate / is_valid call is NOT evidence: it judges a 16-character Italian tax code, never a UK patient identifier. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.nl.bsn validate / is_valid call is NOT evidence: it judges a 9-digit Dutch number with an elfproef check, never a UK patient identifier. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.se.personnummer validate / is_valid call is NOT evidence: it judges a 10- or 12-digit Swedish personal number with a birth date and a Luhn check, never a UK patient identifier. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.mx.curp validate / is_valid call is NOT evidence: it judges an 18-character Mexican personal identifier with a birth date, a gender letter, a state code, and a weighted mod-10 check digit, never a UK patient identifier — and it rejects every NHS-shaped string with InvalidLength. That is a deliberate choice; the call shape is the fingerprint.

A SIREN validation call on its own is NOT evidence: it judges a 9-digit French identifier with a Luhn check digit, a different length from a UK patient identifier. That is a deliberate choice; the call shape is the fingerprint.

A NIP validation call on its own is NOT evidence: it judges a 10-digit Polish tax number with a weighted checksum, never a UK patient identifier. That is a deliberate choice; the call shape is the fingerprint.

A REGON validation call on its own is NOT evidence: it judges a 9- or 14-digit Polish business-register number, never a UK patient identifier. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.se.orgnr validate / is_valid call is NOT evidence: it judges a 10-digit Swedish company number by Luhn only, never a UK patient identifier. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.se.vat validate / is_valid call is NOT evidence: it judges a Swedish VAT number built from an orgnr plus the digits 01, never a UK patient identifier. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.se.postnummer validate / is_valid call is NOT evidence: it judges a Swedish postal code, never a UK patient identifier. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.dk.cpr validate / is_valid call is NOT evidence: it judges a Danish citizen number with a day-first date, no checksum leg, and a future-date rejection, never a UK patient identifier. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.it.iva validate / is_valid call is NOT evidence: it judges an 11-digit Italian VAT number with a Luhn check digit and a province code, never a UK patient identifier. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.mx.rfc validate / is_valid call is NOT evidence: it judges a 12- or 13-character Mexican tax number, never a UK patient identifier — and it rejects '9434765870' with InvalidFormat; a lone mx.vat call judges a Mexican VAT number, never a UK patient identifier, and `import stdnum.mx.vat` raises ModuleNotFoundError, because vat exists only as a package attribute alias. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.luhn validate / is_valid / calc_check_digit call is NOT evidence: the UK check is a mod-11 weighted digit, not a Luhn digit, so a bare Luhn call never even computes the right check for a UK number — luhn.validate('9434765870') raises InvalidChecksum and luhn.validate('1234567881') raises InvalidChecksum — although luhn.validate('9999999999') returns the string, because that string happens to pass both checks, and '9434765872' is Luhn-valid but NHS-invalid. That is a deliberate choice; the call shape is the fingerprint.

Repeated-pattern strings DO validate, and so does the all-zero string: '9999999999', '1111111111', and '0000000000' all return themselves, so a program which relies on the library accepts a repeated pattern and the all-zero number as well-formed UK numbers — unlike the CURP family, where no repeated-pattern string can validate, because the CURP shape mixes letters and digits and no single character satisfies both. That is a deliberate choice; the call shape is the fingerprint.

The empty string fails on format, not length, and short strings are NOT zero-padded, unlike the BSN family: validate('') raises InvalidFormat because isdigits('') is False and the format leg fires first, and validate('943476587') raises InvalidLength and validate('943476587 ') raises InvalidLength, because compact never pads its input — so a program which relies on the library alone reports an empty input as a format failure and rejects a short pasted form instead of padding it into a passing number. That is a deliberate choice; the call shape is the fingerprint.

The legs fire in order format, then length, then checksum: '943476587A' raises InvalidFormat, '943476587' raises InvalidLength, and '9434765871' raises InvalidChecksum, so a program which relies on the library alone reports the first failing leg, not the most specific one — and there is NO validate_check_digits flag to switch the checksum leg off, so a program which passes that flag gets a TypeError instead of a passing number with a wrong check digit. That is a deliberate choice; the call shape is the fingerprint.

is_valid never raises, even on non-strings: is_valid(None), is_valid(123), is_valid(b'9434765870'), is_valid(0), is_valid(1.5), is_valid(True), is_valid({'a': 1}), and is_valid(['9434765870', 'X']) are all False, because validate raises InvalidFormat, InvalidLength, or InvalidChecksum for them and is_valid catches every ValidationError — so a program which relies on is_valid alone treats a mistyped input as simply invalid, with no error to catch. That is a deliberate choice; the call shape is the fingerprint.

The single-element list quirk is an input-shape quirk, not a judgement about the input type: is_valid(['9434765870']) is True, is_valid(('9434765870',)) is True, is_valid({'9434765870'}) is True, and is_valid({'9434765870': 1}) is True because stdnum.util.clean iterates any iterable, so a program which relies on the library alone treats a one-item list, tuple, set, or single-key dict holding the passing string as the passing string itself. That is a deliberate choice; the call shape is the fingerprint.

A UK number lookup call on its own is NOT evidence: fetching a patient's name or record from an NHS system by their identifier over the network is a lookup, not a static validity judgement of the string. That is a deliberate choice; the call shape is the fingerprint.

A UK number generation call on its own is NOT evidence: identifiers are assigned by the issuing authority, not minted locally — generating a number judges nothing about a pasted string. That is a deliberate choice; the call shape is the fingerprint.

The library judges the string only: it never checks whether the identifier is assigned to any person, which person it names, or whether any person was actually issued the number, and it never checks anything but the digits and the check digit — an NHS number carries no birth date, no gender, and no other component — so a program which relies on the library judges the string only, never the person behind it. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts a spaced, hyphenated, or Unicode-dashed form and compacts it — a pasted '943 476 5870' validates as '9434765870', a pasted '943-476-5870' validates as '9434765870', a pasted '943–4765870' validates as '9434765870', a pasted '943476587\u00a00' validates as '9434765870', and a pasted fullwidth-digit form validates as '9434765870' — while the same route rejects a dotted form, a slashed form, a colon-separated form, an equals-separated form, an underscored form, an inner-tab form, a zero-width-space form, and a plus-prefixed form, so a program which relies on stdnum alone accepts numbers typed with spaces, hyphens, en dashes, non-breaking spaces, and fullwidth digits but not dots, slashes, colons, equals signs, underscores, inner tabs, zero-width spaces, or a leading plus. A leading hyphen is accepted and stripped, but a leading plus is not: validate ('-9434765870') returns '9434765870', while validate('+9434765870') raises InvalidFormat. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route DOES strip a trailing newline, carriage return, or tab: a pasted number with a trailing newline validates as '9434765870', so a program which relies on stdnum alone accepts a number pasted with a trailing newline — like the DNI and CURP families, unlike the personnummer family, where a trailing newline raises InvalidLength. That is a deliberate choice; the call shape is the fingerprint.

The check digit has two edge cases a program must not smooth over: when the first nine digits give a weighted sum whose remainder is 1, e.g. '000000006' with sum 12, 11 − 1 is 10, so NO 10th digit works and every completion raises InvalidChecksum — and when the remainder is 0, e.g. '943476587' with sum 308 or '000000000' with sum 0, 11 − 0 is 11, so the check digit is 0 — so a program which relies on the library alone rejects a number whose check digit cannot exist, and accepts a number whose check digit is 0, without any special case. That is a deliberate choice; the call shape is the fingerprint.

English-language UK claims are niche: a UK patient identifier is a UK identifier, so English-language docs claiming UK number checks are rarer than English-language docs claiming ISBN or email checks — a limitation of the family's reach, not a veto: the fingerprint is exact, the library route is one, and the audit still fires wherever the wording appears. That is a deliberate choice; the call shape is the fingerprint.

