# Review standards and decisions

Awesome Tesla is an independent curated directory, not a security certification, endorsement, compatibility guarantee or testing laboratory.

Each new resource is evaluated using the same criteria as pull requests: legitimacy and relevance, supported platforms and models, pricing, authentication and scopes, data collection and privacy, safe use, and maintenance quality. Verify the publisher's current public documentation, app-store entry or source repository. Where material information cannot be established, describe the uncertainty or hold the candidate rather than inventing claims.

## Review status

- **Docs reviewed** — Public primary documentation, app store or source code was consulted on the listed date. It does **not** mean a vehicle, subscription, private account or production integration was tested.
- **Existing listing** — Carried forward from the historic directory. Metadata not supported by evidence is explicitly unknown and a dated review remains pending.
- **Official** — Published by Tesla. This label identifies the publisher, not a guarantee of safety or model-specific compatibility.
- **Held** — Not recommended in the active catalog until the outstanding evidence or safety issue is resolved.

The [JSON catalog](data/resources.json) includes a per-resource date, platform, pricing model and notes, account and authentication requirements, data handling, privacy link where established, compatibility, caution flags, and primary source URLs. A live link check is not a substantive re-review.

## December 25, 2026 additions

All entries below were accepted for directory-level listing with the qualifications in the catalog. No credentials were entered, Tesla permissions granted, virtual keys added, vehicle commands sent, hardware installed, or software subscribed to.

| Resource | Legitimacy / compatibility / price | Permissions, privacy and safe use | Evidence |
| --- | --- | --- | --- |
| Tessie | Published mobile, web and watch companion; model-dependent telemetry; paid plan or one-time purchase after trial | Tesla OAuth: vehicle info, optional location, commands, charging/energy scopes. Supported vehicles may need a virtual key. Cloud trip data, export/delete policy; least privilege. | [Permissions](https://help.tessie.com/article/120-tesla-account-permissions), [privacy](https://www.tessie.com/privacy), [App Store](https://apps.apple.com/us/app/tessie/id1496718223), [telemetry](https://help.tessie.com/article/118-telemetry-methods) |
| PlugShare | Established EV charging map; web/iOS/Android, free map, charging fees separate; filter for exact connector and region | Anonymous use supported; optional account, geolocation, device analytics and behavioral tracking. Deny unnecessary permissions; verify availability with charger operator or Tesla navigation. | [Getting started](https://help.plugshare.com/hc/en-us/articles/6017218141587-Get-started-with-PlugShare), [privacy](https://company.plugshare.com/privacy-embed.html) |
| Home Assistant — Tesla Fleet | Documented integration for vehicles and energy products, China unsupported; software free, hosting/API charges may apply | Developer credentials, Tesla OAuth scopes, hosted public key and supported virtual key. Data/keys on self-hosted instance plus Tesla API; restrict scopes and network exposure; test automations safely. | [Integration setup](https://www.home-assistant.io/integrations/tesla_fleet/), [Fleet API](https://developer.tesla.com/docs/fleet-api/) |
| Teslemetry | Provider's maintained Fleet API/telemetry documentation and paid plans by vehicle or energy site; legacy polling differs | Selectable Tesla OAuth scopes, virtual key, optional vehicle and energy commands; token, VIN, logs and optional cached telemetry processed by provider. Do not grant all scopes unnecessarily. | [Prices](https://teslemetry.com/pricing), [authorization](https://teslemetry.com/docs/getting-started/initial-setup), [privacy](https://teslemetry.com/docs/about/privacy/) |
| evcc | Active home-energy software; MIT core with sponsor-required components excluded; per-device support and API/proxy/hosting costs may apply | Local controller with Tesla cloud API; developer credentials, charging and energy scopes and remote access as documented. Restrict control, protect credentials, qualified electrical installer. | [Tesla integration](https://docs.evcc.io/en/vehicles/tesla-fleet-api/), [Powerwall](https://docs.evcc.io/en/meters/tesla-powerwall-fleet-api/), [source/license](https://github.com/evcc-io/evcc) |
| Tesla Dashcam Viewer | Official viewer for encrypted clips on compatible firmware, no separate fee documented | Tesla account linked at recording; vendor says footage decrypts locally and is not uploaded, keys fetched from Tesla. Preserve encryption, use a private computer. | [Owner manual](https://www.tesla.com/ownersmanual/modely/en_us/GUID-F311BBCA-2532-4D04-B88C-DBA784ADEE21.html) |
| Tesla vehicle safety and security guide | Official publicly readable feature overview; model/version differences | No sign-in to read; follow privacy, recording and local requirements. | [Tesla support](https://www.tesla.com/support/vehicle-safety-security-features) |
| Tesla battery health guide (Model Y) | Official owner manual; test available on supported vehicles, public documentation | No account to read. Test only when concerned and according to exact vehicle manual; never leave occupants in the vehicle while climate is disabled. | [Model Y manual](https://www.tesla.com/ownersmanual/modely/en_us/Owners_Manual.pdf#page=199) |
| Tesla Light Show | Tesla-published xLights instructions and templates; Model 3/Y, S/X 2021+, Cybertruck, qualifying firmware; free tools | No Tesla API access needed; local files/USB; perform only parked with clearance, use audio you have rights to use/share. | [Official guide](https://github.com/teslamotors/light-show) |
| Tesla Wall Connector | Official free compatibility and installation guide; hardware/installation paid | Public docs; app registration requires Tesla account. Electrical work by qualified professionals. | [Wall Connector](https://www.tesla.com/support/charging/wall-connector), [app setup](https://www.tesla.com/support/charging/wall-connector/tesla-app) |
| Tesla Powerwall owner documents | Official manuals for specific Powerwall generations and related hardware; free docs, paid equipment | No sign-in for public docs; protect energy-system access; qualified professionals for electrical work. | [Owner documents](https://www.tesla.com/support/energy/powerwall/documents/documents) |

## Held candidates

| Candidate | Decision and rationale |
| --- | --- |
| TeslaUSB | Hold. Real MIT-licensed project for emulating USB and archiving dashcam footage. Requires compatible single-board computer, storage and network. [Open issue](https://github.com/marcone/teslausb/issues/1049) reports incompatibility with encrypted recordings in 2026.20; do not advise disabling encryption to use it. Reconsider once encrypted archiving/viewing support and network security are documented. |
| Tesla Viewer | Hold. [Source repository](https://github.com/tomassanjuan/tesla-viewer) describes free on-device playback, optional map tiles and experimental/unverified encrypted-clip support accepting Tesla tokens. Use Tesla's official viewer for encrypted clips; reconsider after supported encryption and authentication handling are verified. |
| Scan My Tesla | Hold. Real paid iOS/Android product; requires a vehicle-specific CAN-bus harness and adapter. Public product documentation advertises extra capabilities including controls and performance timing. Privacy/data handling and authorization boundaries need stronger evidence before recommending; avoid driver-facing interaction or unsafe hardware modifications. [Product documentation](https://www.scanmytesla.com/faq). |

## Maintenance decisions

- TeslaMate's repository redirects to the current teslamate-org project, and its current token/legacy API caveats are recorded.
- TezLab is categorized as mobile monitoring rather than an in-car entertainment application; reviewed its subscription and token-handling documentation.
- TeslaJS has not had a repository push since September 2024 according to public GitHub metadata checked on December 25, 2026. Moved to [legacy resources](LEGACY.md) rather than recommending uncertain compatibility.
- Existing listings remain transparently marked pending dated review where evidence has not been recorded. In particular, an older listing's presence does not imply current compatibility or privacy vetting.
- The earlier held PRs [#2](https://github.com/rjohnson3/awesome-tesla/pull/2) and [#19](https://github.com/rjohnson3/awesome-tesla/pull/19) remain excluded pending current functionality/privacy evidence and safe-use design respectively.

## Review cadence

Check links and source repository maintenance weekly with the automated audit. Revisit dated reviews when a provider materially changes price, terms, authentication, compatibility, or features; recheck older documentation on a rolling basis. Treat HTTP blocks, rate limits and network failures as indeterminate. Do not automatically remove entries or reclassify projects from a single automated observation. File or review a correction using the contribution process.

## Initial automated audit

The December 25 refresh checked 97 unique public URLs: 78 responded successfully, none returned a confirmed HTTP 404/410, and 19 were indeterminate (mostly provider bot protection). We corrected two observed canonical cross-host redirects. Seven GitHub repository links were checked; Tesla's official Light Show repository was flagged for older last-push activity, but its supported-vehicle documentation remains useful. These are link observations, not assertions of service availability or security.
