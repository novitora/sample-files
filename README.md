# Novitora sample files

Small files for trying [Novitora](https://novitora.com/?utm_source=github&utm_medium=referral&utm_campaign=sample-files) from an AI assistant, an automation tool or the API, with the result each one should give. Every name, company and figure in them is made up.

- [`files/`](files) holds the files to send.
- [`expected/`](expected) holds what Novitora returned for them on 25 December 2026. A new run gives the same content; sizes can differ by a few bytes.

## Connect

The MCP server is `https://mcp.novitora.com/mcp`. Add it to your assistant with no key, and it opens novitora.com for you to sign in and choose a team. The [MCP guide](https://novitora.com/docs/mcp?utm_source=github&utm_medium=referral&utm_campaign=sample-files) has the steps for Claude, Claude Code, Cursor and others, with a sign-in or an API key.

## Six things to try

Type the request as it stands. Each one uses one tool and takes a few seconds.

| Request | Tool | Expected result |
|---|---|---|
| Turn this drawing into a PDF and give me the link: `https://raw.githubusercontent.com/novitora/sample-files/main/files/floor-plan.dwg` | `convert_file` | [`floor-plan.pdf`](expected/floor-plan.pdf): one page with the plan of four rooms, their sizes and a title block |
| Convert `https://raw.githubusercontent.com/novitora/sample-files/main/files/report.docx` to PDF. | `convert_file` | [`report.pdf`](expected/report.pdf): one page with a heading, a table of five orders and three bullet points |
| Convert `https://raw.githubusercontent.com/novitora/sample-files/main/files/orders.csv` to Excel. | `convert_file` | [`orders.xlsx`](expected/orders.xlsx): a header row and five orders, 1001 to 1005 |
| Merge `https://raw.githubusercontent.com/novitora/sample-files/main/files/invoice-march.pdf` and `https://raw.githubusercontent.com/novitora/sample-files/main/files/invoice-april.pdf` into one PDF. | `merge_pdfs` | [`invoices-merged.pdf`](expected/invoices-merged.pdf): two pages, March first, then April |
| Split `https://raw.githubusercontent.com/novitora/sample-files/main/files/handbook.pdf` after pages 2 and 4. | `split_pdf` | [`handbook-parts.zip`](expected/handbook-parts.zip): three PDFs of two pages each |
| Make this scan searchable: `https://raw.githubusercontent.com/novitora/sample-files/main/files/scan.pdf` | `ocr_pdf` | [`scan-searchable.pdf`](expected/scan-searchable.pdf): looks the same, and you can select and search "Delivery note 5521" |

## Three that must be refused

Nothing is charged for these. The assistant should say why, and give no download link.

| Request | Expected answer |
|---|---|
| Convert `https://raw.githubusercontent.com/novitora/sample-files/main/files/not-a-pdf.pdf` to Word. | The file is plain text with a `.pdf` name, so it is refused as not a PDF |
| Convert `https://raw.githubusercontent.com/novitora/sample-files/main/files/mug.jpg` to MP3. | There is no such conversion |
| Convert `https://novitora.com/private.pdf` to Word. | The link is refused: files are fetched from public addresses outside novitora.com |

## More

| Request | Tool | Expected result |
|---|---|---|
| Compress `https://raw.githubusercontent.com/novitora/sample-files/main/files/mug.jpg` to quality 60. | `compress_image` | [`mug-compressed.jpg`](expected/mug-compressed.jpg): same picture, 68 KB down to about 12 KB |
| Compress `https://raw.githubusercontent.com/novitora/sample-files/main/files/scan.pdf`. | `compress_pdf` | [`scan-compressed.pdf`](expected/scan-compressed.pdf): 63 KB down to about 48 KB |
| Put `https://raw.githubusercontent.com/novitora/sample-files/main/files/mug.jpg` and `https://raw.githubusercontent.com/novitora/sample-files/main/files/mug.png` into one PDF. | `images_to_pdf` | A two-page PDF, one picture on each page |
| Remove the background from `https://raw.githubusercontent.com/novitora/sample-files/main/files/mug.jpg`. | `remove_background` | [`mug-cutout.png`](expected/mug-cutout.png): the red mug on a transparent background |
| Convert `https://raw.githubusercontent.com/novitora/sample-files/main/files/orders.csv` to JSON. | `convert_file` | [`orders.json`](expected/orders.json): a list of five orders |
| How many Novitora credits do I have left? | `get_credits` | A number |

Some assistants offer fewer tools: background removal is not available in every one.

## Good to know

- A download link works for one hour, and the files are deleted within 24 hours.
- Most jobs here cost 1 API credit; background removal costs 10. A refused or failed job costs nothing.
- To send your own file, give a public link to it, or attach it if your assistant can pass files on.

Questions: [support@novitora.com](mailto:support@novitora.com). The files are made by the two scripts in [`scripts/`](scripts) and are free to use under the [MIT licence](LICENSE).
