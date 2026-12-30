# Novitora sample files

Small files for trying [Novitora](https://novitora.com/?utm_source=github&utm_medium=referral&utm_campaign=sample-files) from an AI assistant, an automation tool or the API, with the result each one should give. Every name, company and figure in them is made up.

- [`files/`](files) holds the files to send.
- [`expected/`](expected) holds what Novitora returned for them on 25 December 2026, and on 30 December for the floor plan. A new run gives the same content; sizes can differ by a few bytes.

## Connect

The MCP server is `https://mcp.novitora.com/mcp`. Add it to your assistant with no key, and it opens novitora.com for you to sign in and choose a team. The [MCP guide](https://novitora.com/docs/mcp?utm_source=github&utm_medium=referral&utm_campaign=sample-files) has the steps for Claude, Claude Code, Cursor and others, with a sign-in or an API key.

## Six things to try

Type the request as it stands. Each one uses one tool and takes a few seconds.

| Request | Tool | Expected result |
|---|---|---|
| Turn this drawing into a PDF and give me the link: `https://raw.githubusercontent.com/novitora/sample-files/main/files/floor-plan.dwg` | `convert` | [`floor-plan.pdf`](expected/floor-plan.pdf): one A3 page at 1:50 with the plan of four rooms, their sizes and a title block. The 12000 along the top measures 240 mm |
| Convert `https://raw.githubusercontent.com/novitora/sample-files/main/files/report.docx` to PDF. | `convert` | [`report.pdf`](expected/report.pdf): one page with a heading, a table of five orders and three bullet points |
| Convert `https://raw.githubusercontent.com/novitora/sample-files/main/files/orders.csv` to Excel. | `convert` | [`orders.xlsx`](expected/orders.xlsx): a header row and five orders, 1001 to 1005 |
| Merge `https://raw.githubusercontent.com/novitora/sample-files/main/files/invoice-march.pdf` and `https://raw.githubusercontent.com/novitora/sample-files/main/files/invoice-april.pdf` into one PDF. | `merge-pdf` | [`invoices-merged.pdf`](expected/invoices-merged.pdf): two pages, March first, then April |
| Split `https://raw.githubusercontent.com/novitora/sample-files/main/files/handbook.pdf` after pages 2 and 4. | `split-pdf` | Three PDFs of two pages each, and one ZIP with all of them: [`handbook-parts.zip`](expected/handbook-parts.zip) |
| Make this scan searchable: `https://raw.githubusercontent.com/novitora/sample-files/main/files/scan.pdf` | `ocr-pdf` | [`scan-searchable.pdf`](expected/scan-searchable.pdf): looks the same, and you can select and search "Delivery note 5521". The text also comes as a `.txt` file |

## Three that must be refused

Nothing is charged for these. The assistant should say why, and give no download link.

| Request | Expected answer |
|---|---|
| Merge `https://raw.githubusercontent.com/novitora/sample-files/main/files/invoice-march.pdf` and `https://raw.githubusercontent.com/novitora/sample-files/main/files/not-a-pdf.pdf` into one PDF. | The second file is plain text with a `.pdf` name, and only PDFs can be merged |
| Convert `https://raw.githubusercontent.com/novitora/sample-files/main/files/mug.jpg` to MP3. | There is no such conversion |
| Convert `https://novitora.com/private.pdf` to Word. | The link is refused: it leads to an address that is not public |

## More

| Request | Tool | Expected result |
|---|---|---|
| Compress `https://raw.githubusercontent.com/novitora/sample-files/main/files/mug.jpg` to quality 60. | `compress-image` | [`mug-compressed.jpg`](expected/mug-compressed.jpg): same picture, 68 KB down to about 12 KB |
| Compress `https://raw.githubusercontent.com/novitora/sample-files/main/files/scan.pdf`. | `compress-pdf` | [`scan-compressed.pdf`](expected/scan-compressed.pdf): 63 KB down to about 48 KB |
| Put `https://raw.githubusercontent.com/novitora/sample-files/main/files/mug.jpg` and `https://raw.githubusercontent.com/novitora/sample-files/main/files/mug.png` into one PDF. | `convert` | A two-page PDF, one picture on each page |
| Remove the background from `https://raw.githubusercontent.com/novitora/sample-files/main/files/mug.jpg`. | `remove-background` | [`mug-cutout.png`](expected/mug-cutout.png): the red mug on a transparent background |
| Convert `https://raw.githubusercontent.com/novitora/sample-files/main/files/orders.csv` to JSON. | `convert` | [`orders.json`](expected/orders.json): a list of five orders |
| Make this video smaller: `https://raw.githubusercontent.com/novitora/sample-files/main/files/film.mp4` | `compress-video` | The same five seconds of sea in a smaller MP4 |
| Take the sound out of `https://raw.githubusercontent.com/novitora/sample-files/main/files/film.mp4` and make it 640 pixels wide. | `edit-video` | A silent MP4, 640 x 360 |
| Remove the noise from this recording: `https://raw.githubusercontent.com/novitora/sample-files/main/files/speech.mp3` | `clean-audio` | A cleaner MP3 of about 20 seconds, a voice reading a poem |
| How many Novitora credits do I have left? | `get-account` | A number |

Some assistants offer fewer tools: background removal is not available in every one.

## Good to know

- A download link works for 24 hours. Then the files are deleted.
- Most requests here cost 1 credit, a Word file to PDF costs 2 and removing a background 5. A refused or failed job costs nothing.
- To send your own file, give a public link to it, or attach it if your assistant can pass files on.

Questions: [support@novitora.com](mailto:support@novitora.com). The documents, pictures and the drawing are made by the two scripts in [`scripts/`](scripts) and are free to use under the [MIT licence](LICENSE). The film and the recording are free of rights: the sea is by Rhetos (Wikimedia Commons, CC0 1.0), the voices are from LibriVox (public domain).
