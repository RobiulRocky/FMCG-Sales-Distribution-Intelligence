// Power Query M — RetailAudit
// In Power BI Desktop: Get Data > Blank Query > Advanced Editor.
// Public raw CSV source; refreshes from the repository's main branch.
let
    Source = Csv.Document(
        Web.Contents("https://raw.githubusercontent.com/RobiulRocky/FMCG-Sales-Distribution-Intelligence/main/data/retail_audit_synthetic.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers, {
        {"store_id", type text}, {"area", type text}, {"store_type", type text},
        {"brand", type text}, {"category", type text}, {"sku", type text},
        {"price_bdt", Int64.Type}, {"stock_units", Int64.Type},
        {"shelf_facings", Int64.Type}, {"competitor_brands", Int64.Type},
        {"promotion", type text}, {"available", type text}
    }),
    CleanText = Table.TransformColumns(Types, {
        {"area", Text.Trim, type text}, {"brand", Text.Trim, type text},
        {"available", Text.Trim, type text}, {"promotion", Text.Trim, type text}
    })
in
    CleanText
