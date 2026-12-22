# What is a private EVM blockchain, and who offers one?

*A 2026 guide: seven providers, privacy architecture and independent compatibility testing*

A private EVM blockchain is a permissioned network that runs Ethereum Virtual Machine (EVM) smart contracts, with participation governed by an operator or a group of institutions. Options include Hyperledger Besu, Oracle Blockchain Platform, J.P. Morgan Kinexys, HashSphere, Zenith on Canton, Avalanche Evergreen and Rayls Sovereign with its Private Network Hub; they differ in membership controls, transaction confidentiality and connections to public networks.

*Author: Anzoro · Published: 6 December 2026 · Revised: 22 December 2026 · Data captured: 2 December 2026 (UTC). This is a technical comparison, not legal, investment or compliance advice.*

**How to read the evidence labels**

- **[Documented]**: Stated in a named source linked in the text, rather than established by my own network tests.
- **[Observed]**: I measured it myself on 2 December 2026. The raw captures and reproduction commands are linked in the Reproduce section.
- **[Inference]**: my reading of the evidence. Treat it as a hypothesis.

## Key findings

1. **"Private" has three separable meanings:** permissioned access, confidential transactions, and isolation from (or connection to) public networks. A provider can offer one without the others (section 1).
2. **[Documented]** Besu private networks give an operator control over membership, but Besu's maintainers are retiring Tessera-based privacy, so confidentiality needs a separate mechanism (section 1).
3. **[Documented]** Providers differ in design. Rayls combines institution-run Sovereign ledgers, a shared Private Network Hub and a public chain, with an auditor view that is limited to Hub-recorded transactions (sections 2 and 3).
4. **[Observed]** On 2 December 2026, Base, Rayls Public Chain and Avalanche C-Chain matched Ethereum's outcome on 36, 33 and 26 of 39 comparable read-only probes, respectively. All three execution CSV/JSON captures and all four header captures are linked in the Reproduce section. A match includes an identical result or an error on both sides, not necessarily successful execution (section 4).
5. **[Observed]** Rayls Public Chain returned the same 26 block-header keys as Ethereum. Avalanche had the most header-key differences in this sample. Check the specific features your contracts rely on rather than assuming that all EVM-compatible chains behave alike (sections 4.1 to 4.6).

---

## 1. "Private" means three different things

When someone says a chain is "private", they may mean any of three separate properties. Ask about each one.

```mermaid
flowchart TD
    A["Private EVM blockchain"] --> B["Permissioning: who can participate?"]
    A --> C["Confidentiality: who can read the data?"]
    A --> D["Connectivity: where can assets and messages move?"]
```

| Meaning | The question to ask |
| --- | --- |
| Permissioned | Who may run validators and submit transactions, and who decides? |
| Confidential | Who can read transaction contents, and is that enforced by cryptography or only by policy? |
| Isolated or connected | Can assets and messages move to public networks, and through what mechanism? |

- **[Documented]** Besu's own documentation describes a private (permissioned) network as one not connected to Ethereum Mainnet or a testnet, which typically uses a different chain ID and proof-of-authority consensus (QBFT or IBFT 2.0) ([Besu private networks](https://docs.besu-eth.org/private-networks)). That covers the first and third properties, not confidentiality.
- **[Documented]** An Ethereum Foundation framework for institutions makes the same distinction: a private ledger is not automatically privacy-preserving, and what matters is how privacy is enforced ([Ethereum Foundation IPTF](https://iptf.ethereum.org/blog/public-rails-vs-private-ledgers/)).
- **[Documented]** Besu's add-on for confidential transactions, Tessera-based privacy, is being sunset. Besu's maintainers announced that they will deprecate and remove Tessera privacy and smart-contract-based permissioning, pointing to application-layer alternatives ([LF Decentralized Trust blog](https://lfdecentralizedtrust.org/blog/sunsetting-tessera-and-simplifying-hyperledger-besu)).
- **[Inference]** For an institution, confidentiality on a Besu-based chain therefore depends on a mechanism chosen on top of the client. Check which one a provider uses.
- **[Documented]** "Private EVM" is also used in a narrower sense. Paladin, a Linux Foundation Decentralized Trust Labs project, describes Pente: privacy groups that run an EVM, using Besu's EVM as a code module, on top of a base ledger ([Paladin Pente](https://lf-decentralized-trust-labs.github.io/paladin/head/architecture/pente)).

---

## 2. Who offers one

| Provider | What is documented | Status I could confirm (2 Dec 2026) | Source |
| --- | --- | --- | --- |
| Hyperledger Besu | Open-source Ethereum client. Its docs describe private networks that typically use a different chain ID and proof-of-authority consensus (QBFT or IBFT 2.0). | Available | [Besu docs](https://docs.besu-eth.org/private-networks) |
| Oracle Blockchain Platform Enterprise Edition | Release 26.3.1 adds Besu support for permissioned EVM applications. | Limited availability announced for October 2026 | [Oracle blog](https://blogs.oracle.com/blockchain/oracle-blockchain-platform-enterprise-edition-brings-governed-digital-asset-applications-to-hyperledger-besu) |
| J.P. Morgan Kinexys | J.P. Morgan's Project Epic whitepaper describes an EVM-based permissioned blockchain. Separately, the bank developed Quorum, a permissioned Ethereum fork; I make no claim about what Kinexys runs today. JPM Coin has also been extended to Base and to Canton. | In use by the bank | [Project Epic whitepaper](https://www.jpmorgan.com/kinexys/documents/JPMC-Kinexys-Project-Epic-Whitepaper-2024.pdf), [The Block, Jan 2026](https://www.theblock.co/news/business/2026-01-07-jpmorgan-jpm-coin-canton-384575) |
| Hashgraph HashSphere | A private, permissioned, EVM-compatible network powered by Hedera technology. | General availability announced 4 May 2026 | [Hedera product page](https://hedera.com/product/hashsphere/), [Hashgraph announcement](https://www.prnewswire.com/news-releases/hashgraph-unveils-three-major-announcements-at-hederacon-in-miami-302761596.html) |
| Zenith (on Canton) | An EVM execution layer where each EVM transaction is wrapped in a native Canton transaction. A customizable "Zenith Stack" for institutions is also described. | Announced March 2026 with a Q2 2026 mainnet target. A public EVM testnet was announced on 28 Sep 2026, and a partner post on 30 Sep still described mainnet as a coming launch. A 24 Nov 2026 interview says the team is moving toward mainnet. I could not confirm a Canton MainNet launch. | [Canton blog](https://www.canton.network/blog/ethereum-and-canton-unifying-public-innovation-with-institutional-scale), [launch release](https://www.crypto-reporter.com/newsfeed/zenith-launches-as-the-evm-layer-for-canton-network-merging-ethereums-developer-ecosystem-into-wall-streets-blockchain-123229/), [testnet post](https://forum.canton.network/t/zenith-evm-testnet-now-live-and-publicly-accessible/9239), [Kaiko post](https://forum.canton.network/t/kaiko-deploys-institutional-grade-oracle-on-canton-s-zenith-evm-layer/9249), [interview](https://genfinity.io/2026/11/24/zenith-canton-network-atomic-evm-svm-heslin-kim/) |
| Avalanche (Evergreen) | Avalanche launched Evergreen in 2023 as a program for institutional blockchain deployments. | Program announcement only; I did not test an Evergreen chain | [Avalanche blog](https://www.avax.network/about/blog/avalanche-launches-evergreen-for-institutional-blockchain-deployments/) |
| Rayls | Institution-run EVM ledgers (Sovereign) connected through a shared Private Network Hub, plus a public chain. | Public Chain mainnet live (chain ID 72957, observed 2 Dec 2026). Sovereign and Private Network Hub are documented; I could not confirm which private deployments are in production. | See section 3 |

This list is not a ranking, and it is not exhaustive.

---

## 3. Where Rayls fits

[Rayls](https://rayls.com/?utm_source=github&utm_medium=community&utm_campaign=the_rail) combines institution-run ledgers, a shared private network and a public chain. The first two are most relevant when a bank needs a private EVM deployment.

- **Rayls Sovereign.** **[Documented]** An institution's own EVM-compatible ledger, installed inside its own perimeter. Its execution layer is built on Reth, it lists EVM hardforks from Homestead through Prague enabled from genesis, and it works with standard Ethereum tools such as Hardhat, Foundry, ethers.js and MetaMask. The docs say the ledger holds plaintext balances and contract state that never leave the institution ([Sovereign architecture](https://docs.rayls.com/docs/rayls-sovereign-architecture)).
- **Private Network Hub.** **[Documented]** A shared EVM blockchain that connects institutions in a Private Network. Each institution connects to the Hub, and the docs say institutions do not communicate with each other directly. The Hub validates cryptographic proofs, keeps the member and token registries, and enforces the governance policies set by the network operator. The Hub's platform can be any EVM-based platform, and Rayls recommends Hyperledger Besu ([Private Network Hub](https://docs.rayls.com/docs/private-network-hub)).
- **Rayls Public Chain.** **[Documented]** A public mainnet with chain ID 72957 and USDr as the gas token ([Add Rayls to a wallet](https://docs.rayls.com/docs/how-to-add-rayls-to-your-web3-wallet)). It runs on Axyl, the Rayls protocol client, which its publicly available source-code repository describes as EVM execution built on reth plus DAG-based BFT consensus (Narwhal and Bullshark), serving the standard Ethereum JSON-RPC API under the BUSL-1.1 license ([Axyl repository](https://github.com/raylsnetwork/axyl)). The public chain was announced on 1 May 2026 ([press release](https://www.globenewswire.com/news-release/2026/05/01/3286052/0/en/Rayls-Launches-Public-Chain-Advancing-its-Mission-to-Bring-Global-Finance-Onchain.html)).

**What a compliance reader should notice**

- **Shielded from the public, not from the auditor, within a defined scope.** **[Documented]** Cross-institution transactions recorded on the Private Network Hub are encrypted. The docs describe a designated Private Network Auditor, usually a regulator, who can be given decryption keys for a read-only view of that Hub data, and who cannot move value ([Rayls Sovereign](https://docs.rayls.com/docs/a-warm-introduction-rayls-sovereign), [Relayer](https://docs.rayls.com/docs/rayls-relayer)). The Auditor Explorer reads the Hub's transaction record and not any institution's own ledger ([receivables use case](https://docs.rayls.com/docs/rayls-node-use-cases-receivables)). So transactions that stay inside a Sovereign ledger are outside that Hub-level view; the institution sees them through its own internal explorer.
- **The Hub is shared.** **[Documented]** The docs list the Hub as a component the institution connects to but does not own; the Private Network operator sets it up, runs it and governs it. For governance, the operator's role matters as much as the technology.
- **Enygma Public** is documented as a **testnet** pilot ([docs](https://docs.rayls.com/docs/try-enygma-public-on-testnet)). I did not test it, and nothing in this piece depends on it.

**What I did not verify:** I did not have authorised access to a Sovereign ledger or a Private Network Hub, so every statement above about them is documentation, not measurement.

---

## 4. What I checked myself: how "EVM-compatible" varies in practice

I did not have authorised RPC access to the private deployments discussed in this piece, so I could not test one. (A private chain can expose an RPC interface; access controls decide who may use it.) I tested the public mainnet endpoints of Base, Avalanche C-Chain and Rayls against Ethereum to see how EVM behaviour differs in practice. The findings below describe **public endpoints only**. They say nothing about private deployments of these stacks.

**Endpoints used** (all public, queried on 2 December 2026): Ethereum mainnet via PublicNode, [Base](https://docs.base.org/base-chain/quickstart/connecting-to-base.md), [Avalanche C-Chain](https://docs.avax.network/docs/rpcs), and [Rayls mainnet](https://docs.rayls.com/docs/how-to-add-rayls-to-your-web3-wallet) (chain ID 72957).

### 4.1 Block-header format **[Observed]**

| Header field | Ethereum | Base | Avalanche C-Chain | Rayls Public Chain |
| --- | --- | --- | --- | --- |
| `baseFeePerGas` | present | present | present | present |
| `withdrawalsRoot` | present | present | absent | present |
| `blobGasUsed`, `excessBlobGas`, `parentBeaconBlockRoot` | present | present | present | present |
| `requestsHash` | present | present | absent | present |
| Fields beyond Ethereum's set | none | 1 (`timestampMs`) | 13 | none |
| Version string the endpoint reports | reth/v2.11.0 | reth, base/v1.5.6 | avalanchego/1.15.3 | 1.5.3 (no client name) |

- Rayls Public Chain returns the same 26 header keys as Ethereum.
- Avalanche omits three keys that Ethereum has (`withdrawals`, `withdrawalsRoot`, `requestsHash`) and adds 13 of its own (for example `blockGasCost`, `extDataHash` and `settledHeight`).
- Do not infer a client from the Rayls version string.
- The counts come from the `latest_block` object saved in each `rpc_probe_*.json` file. `python scripts/header_diff.py <ethereum.json> <other.json>` recomputes them (see Reproduce).

### 4.2 Execution behaviour: 39 comparable probes **[Observed]**

I ran 47 read-only probes per chain against Ethereum. Seven are environment-specific (chain ID, timestamp and similar) and are recorded but not compared. One of the remaining 40 probes checks the USDr token address on Rayls. Since it is a chain-specific deployment, I exclude it from the main comparison. The main comparison uses the other 39 probes. The reported outcomes fall into three groups: identical result, error on both endpoints, or different. An error on both sides counts as the same outcome, not proof of EVM compatibility or successful execution. The figures describe this probe set only, not a general compatibility percentage.

The December 2 execution captures for [Base](data/probes_base_vs_ethereum_20261202T193517Z.csv), [Rayls Public Chain](data/probes_rayls_vs_ethereum_20261202T194828Z.csv) and [Avalanche C-Chain](data/probes_avalanche_c_vs_ethereum_20261202T193808Z.csv) each contain 47 probes. The published CSV files allow readers to recount the results directly without rerunning the RPC calls.

| Chain vs Ethereum | Identical result | Error on both | Different | Same outcome |
| --- | --- | --- | --- | --- |
| Base | 24 | 12 | 3 | 36 of 39 |
| Rayls Public Chain | 21 | 12 | 6 | 33 of 39 |
| Avalanche C-Chain | 21 | 5 | 13 | 26 of 39 |

**Raw 40-probe results, kept for reproducibility** (they include the Rayls-only USDr address probe):

| Chain vs Ethereum | Identical result | Error on both | Different | Same outcome |
| --- | --- | --- | --- | --- |
| Base | 25 | 12 | 3 | 37 of 40 |
| Rayls Public Chain | 21 | 12 | 7 | 33 of 40 |
| Avalanche C-Chain | 22 | 5 | 13 | 27 of 40 |

In the raw table, the USDr probe counts as identical for Base and Avalanche (no code on either side) and as a difference for Rayls (the Rayls endpoint returned a single byte, `0x00`, there, while Ethereum returned empty code).

### 4.3 Where each chain differs [Observed]

Every other probe produced a matching outcome on all three chains. For most of them the result was identical: PUSH0, BLOBHASH, TSTORE/TLOAD, MCOPY, precompiles 0x01 to 0x08, the short-input call to the P256VERIFY address, code at the exact size limit, init code at the exact size limit, `estimateGas` behaviour, and the code at Multicall3, CreateX, the Safe singleton factory and the deterministic deployment proxy. For the deliberate error cases (code and init code one byte over the limit, the invalid 0xfe opcode, and BLAKE2f and point-evaluation calls with short input) both chains in the pair returned an error. The P256VERIFY short-input call returned empty data; this alone does not establish whether signature verification is implemented. Likewise, matching BLS errors do not establish successful execution on valid inputs.

| Feature | Base | Avalanche C-Chain | Rayls Public Chain |
| --- | --- | --- | --- |
| CLZ opcode (labelled Osaka in my probe script) | same result as Ethereum | error: opcode not defined | error: `NotActivated` |
| Seven BLS12-381 precompiles (0x0b to 0x11, [EIP-2537](https://eips.ethereum.org/EIPS/eip-2537)) | reject short input, like Ethereum | return an empty success where Ethereum errors | reject short input, like Ethereum |
| Code at the [EIP-4788](https://eips.ethereum.org/EIPS/eip-4788) and [EIP-2935](https://eips.ethereum.org/EIPS/eip-2935) addresses | same as Ethereum | no code | no code |
| Code at the [EIP-7002](https://eips.ethereum.org/EIPS/eip-7002) and [EIP-7251](https://eips.ethereum.org/EIPS/eip-7251) addresses | no code | no code | no code |
| Permit2 code (address per [Uniswap docs](https://developers.uniswap.org/docs/protocols/permit2/overview)) | same size as Ethereum, 34 bytes differ | same size as Ethereum, same 34 bytes differ | no code at the canonical address |

- Ethereum has deployed code at all four system-contract addresses.
- **[Observed]** Permit2: on Ethereum, Base and Avalanche the code is 9,152 bytes, and Base and Avalanche differ from Ethereum in the same 34 bytes (within offsets 6975 to 7014). Each chain's own 32-byte chain ID appears inside its own copy of the code.
- **[Inference]** Permit2's source declares a cached EIP-712 domain separator and a cached chain ID as immutable variables (see `src/EIP712.sol` in the [Uniswap Permit2 repository](https://github.com/Uniswap/permit2)), and Solidity writes immutable values into the deployed code at construction ([Solidity docs](https://docs.soliditylang.org/en/latest/contracts.html#constant-and-immutable-state-variables)). The pattern I saw fits that design. I did not map the 34 differing bytes to those variables, so I do not claim the exact cause. The original standalone Permit2 diff output is not archived separately; the Base and Avalanche execution JSON files contain raw outputs that can be used for further comparison.
- **[Inference]** Avalanche's BLS result is what a call to an address with no precompile looks like. I did not test this beyond the short-input call.
- On Rayls, "no code at the canonical Permit2 address on 2 December 2026" does not mean Permit2 is unavailable by other means.

### 4.4 RPC method availability **[Observed]**

Several methods failed on one endpoint or another (for example `debug_traceCall`, `trace_block` and `txpool_status`). These errors may reflect endpoint configuration, such as free-tier filters. I did not establish the cause of each one, and they are not evidence about the chains. They are in the raw files for completeness. My `debug_traceCall` probe also sends a call with no `to` address, which at least one endpoint rejects for that reason alone.

### 4.5 What this shows

**[Inference]** Compatibility has layers. A chain can match Ethereum's block-header format and still differ in precompiles, opcodes or the system contracts that Ethereum's consensus layer relies on. Avalanche's header carries the `parentBeaconBlockRoot` field, yet I found no code at the EIP-4788 contract address. All three non-Ethereum chains differ from Ethereum somewhere, and I make no claim that any difference is a defect. Several items relate to Ethereum's consensus infrastructure, which a chain with different consensus may not need. Section 4.6 distinguishes Axyl's documented design from what the probes establish. For an institution, the practical point is to verify the specific features its contracts rely on.

### 4.6 What Axyl's design explains

[Documented] Axyl is the protocol client used for Rayls Public Chain. In its public source, the [ConsensusRegistry interface](https://github.com/raylsnetwork/axyl/blob/main/crates/execution/evm/src/system_calls.rs) includes validator lifecycle and committee information. The [Axyl EVM documentation](https://github.com/raylsnetwork/axyl/blob/main/doc/crates/execution/evm.md) describes system calls that update the registry at epoch boundaries. This documents a Rayls-specific mechanism for managing validators.

[Observed] The Rayls mainnet header capture returned chain ID 72957 and contains `requestsHash`. The execution results show that short inputs to the seven BLS12-381 precompile addresses returned errors, CLZ returned `NotActivated`, and the four Ethereum system-contract addresses returned empty code.

[Inference] The observations are consistent with differences between Rayls and Ethereum's execution and consensus design. CLZ belongs to Ethereum's Osaka upgrade ([EIP-7939](https://eips.ethereum.org/EIPS/eip-7939)). The observed error establishes the behaviour of that call at the time of the test, not the entire fork schedule. Neither a present `requestsHash` field nor short-input BLS errors prove full Prague support.

I also received a private explanation about the fork configuration and system contracts. I have not established the exact December 2 mainnet genesis allocations or fork schedule from a dated Axyl source revision, so I do not use that reply as public evidence. The linked Axyl code and documentation describe the design available on the repository's current main branch, not a verified December 2 deployment snapshot.

For developers, the useful distinction is that EVM execution and consensus infrastructure are separate. The public probes are a starting point for checking contract dependencies. They do not replace application testing on the intended network.

---

## 5. Questions to ask any provider

1. Who runs the validators, and who can add or remove one?
2. Who can read transaction contents? Is that enforced by cryptography or by policy?
3. Who can decrypt for an auditor, and what is the process?
4. Which EVM fork level does the chain run, and which system contracts and precompiles are available?
5. How do assets move to public networks, and who operates that bridge or hub?
6. What does an upgrade require from every participant?

---

## 6. Choosing a private EVM deployment

For an institution that wants its own ledger, Besu and Rayls Sovereign are two options to evaluate against its requirements. Where multiple institutions need to transact, the design of the shared network and its audit scope also matter. The public-chain probes here help identify dependencies to test, but an institution should validate those dependencies on its intended private deployment.

---

## 7. Limits of this piece

- Everything in section 4 comes from **public endpoints on one day**. No private deployment was tested.
- Statements about Rayls Sovereign and the Private Network Hub are documentation, not measurement.
- The Axyl documentation and source describe its validator-management design. I have not verified the exact fork schedule or genesis allocations at the time of the probes.
- Execution probes used the latest available state, rather than a common pinned block. Matching results, including matching errors, do not prove feature completeness or application compatibility.
- I used one Ethereum reference endpoint (PublicNode). An earlier run on a different public endpoint was rate-limited and is excluded.
- Provider status is time-sensitive. Zenith in particular was still pre-mainnet in the sources I found.
- Provider announcements and public technical documentation are distinguished from my measurements.

---

## Reproduce

Python scripts in [`scripts/`](scripts) make read-only JSON-RPC calls. No transactions are sent. Scripts: [`probe_rpc.py`](scripts/probe_rpc.py), [`run_probes.py`](scripts/run_probes.py), [`permit2_diff.py`](scripts/permit2_diff.py), [`header_diff.py`](scripts/header_diff.py), and the helper [`rpcutil.py`](scripts/rpcutil.py).

Replace every value in angle brackets (`<...>`) with your own. They are placeholders, not literal PowerShell arguments.

```
python -m pip install -r requirements.txt

python scripts/probe_rpc.py "<RPC_URL>" <label>

python scripts/run_probes.py "<RPC_URL_A>" <label_a> "<RPC_URL_B>" <label_b>

python scripts/permit2_diff.py

python scripts/header_diff.py data/<ethereum_file>.json data/<other_file>.json
```

The execution probes in this piece were run with the public endpoints below. Public endpoints are rate-limited and can change, so results may differ on another day.

```
python scripts/run_probes.py "https://mainnet.base.org" base "https://ethereum-rpc.publicnode.com" ethereum

python scripts/run_probes.py "https://api.avax.network/ext/bc/C/rpc" avalanche_c "https://ethereum-rpc.publicnode.com" ethereum

python scripts/run_probes.py "https://mainnet-rpc.rayls.com" rayls "https://ethereum-rpc.publicnode.com" ethereum
```

Raw results currently available for this piece (UTC timestamps in file names) are in [`data/`](data).

- Header and method probes:
  - [`rpc_probe_base_20261202T154143Z.json`](data/rpc_probe_base_20261202T154143Z.json)
  - [`rpc_probe_avalanche_c_20261202T154204Z.json`](data/rpc_probe_avalanche_c_20261202T154204Z.json)
  - [`rpc_probe_ethereum_20261202T161220Z.json`](data/rpc_probe_ethereum_20261202T161220Z.json)
  - [`rpc_probe_rayls_20261202T191902Z.json`](data/rpc_probe_rayls_20261202T191902Z.json)
- Execution probes:
  - Base: [CSV](data/probes_base_vs_ethereum_20261202T193517Z.csv) · [raw JSON](data/probes_base_vs_ethereum_20261202T193517Z.json)
  - Avalanche C-Chain: [CSV](data/probes_avalanche_c_vs_ethereum_20261202T193808Z.csv) · [raw JSON](data/probes_avalanche_c_vs_ethereum_20261202T193808Z.json)
  - Rayls Public Chain: [CSV](data/probes_rayls_vs_ethereum_20261202T194828Z.csv) · [raw JSON](data/probes_rayls_vs_ethereum_20261202T194828Z.json)

To recompute the header comparison from the archived JSON files:

```powershell
python scripts/header_diff.py data/rpc_probe_ethereum_20261202T161220Z.json data/rpc_probe_base_20261202T154143Z.json
python scripts/header_diff.py data/rpc_probe_ethereum_20261202T161220Z.json data/rpc_probe_avalanche_c_20261202T154204Z.json
python scripts/header_diff.py data/rpc_probe_ethereum_20261202T161220Z.json data/rpc_probe_rayls_20261202T191902Z.json
```

To recount the execution CSV results in PowerShell, group the `compare` column. Exclude the seven environment-specific results and the USDr address row for the 39-probe comparison.

```powershell
Import-Csv data/probes_base_vs_ethereum_20261202T193517Z.csv |
    Where-Object { $_.compare -ne 'n/a (env-specific)' -and $_.probe -notmatch 'USDr token address' } |
    Group-Object compare | Select-Object Name, Count
Import-Csv data/probes_rayls_vs_ethereum_20261202T194828Z.csv |
    Where-Object { $_.compare -ne 'n/a (env-specific)' -and $_.probe -notmatch 'USDr token address' } |
    Group-Object compare | Select-Object Name, Count
Import-Csv data/probes_avalanche_c_vs_ethereum_20261202T193808Z.csv |
    Where-Object { $_.compare -ne 'n/a (env-specific)' -and $_.probe -notmatch 'USDr token address' } |
    Group-Object compare | Select-Object Name, Count
```

Add the `same` and `both_error` counts for the same-outcome total. The different-result and error-versus-result groups make up the remaining probes.

## Sources

- Besu: [private networks](https://docs.besu-eth.org/private-networks), [Sunsetting Tessera and simplifying Besu](https://lfdecentralizedtrust.org/blog/sunsetting-tessera-and-simplifying-hyperledger-besu)
- [Ethereum Foundation IPTF, public rails vs private ledgers](https://iptf.ethereum.org/blog/public-rails-vs-private-ledgers/)
- [Paladin Pente](https://lf-decentralized-trust-labs.github.io/paladin/head/architecture/pente)
- [Oracle Blockchain Platform blog](https://blogs.oracle.com/blockchain/oracle-blockchain-platform-enterprise-edition-brings-governed-digital-asset-applications-to-hyperledger-besu)
- J.P. Morgan: [Project Epic whitepaper](https://www.jpmorgan.com/kinexys/documents/JPMC-Kinexys-Project-Epic-Whitepaper-2024.pdf); The Block: [JPM Coin on Canton](https://www.theblock.co/news/business/2026-01-07-jpmorgan-jpm-coin-canton-384575)
- Hashgraph: [HashSphere product page](https://hedera.com/product/hashsphere/), [May 2026 announcement](https://www.prnewswire.com/news-releases/hashgraph-unveils-three-major-announcements-at-hederacon-in-miami-302761596.html)
- Zenith: [Canton blog](https://www.canton.network/blog/ethereum-and-canton-unifying-public-innovation-with-institutional-scale), [launch release](https://www.crypto-reporter.com/newsfeed/zenith-launches-as-the-evm-layer-for-canton-network-merging-ethereums-developer-ecosystem-into-wall-streets-blockchain-123229/), [testnet post, 28 Sep 2026](https://forum.canton.network/t/zenith-evm-testnet-now-live-and-publicly-accessible/9239), [Kaiko post, 30 Sep 2026](https://forum.canton.network/t/kaiko-deploys-institutional-grade-oracle-on-canton-s-zenith-evm-layer/9249), [interview, 24 Nov 2026](https://genfinity.io/2026/11/24/zenith-canton-network-atomic-evm-svm-heslin-kim/)
- [Avalanche Evergreen announcement](https://www.avax.network/about/blog/avalanche-launches-evergreen-for-institutional-blockchain-deployments/)
- Rayls docs: [Sovereign architecture](https://docs.rayls.com/docs/rayls-sovereign-architecture), [Rayls Sovereign overview](https://docs.rayls.com/docs/a-warm-introduction-rayls-sovereign), [Relayer](https://docs.rayls.com/docs/rayls-relayer), [receivables use case](https://docs.rayls.com/docs/rayls-node-use-cases-receivables), [Private Network Hub](https://docs.rayls.com/docs/private-network-hub), [Add Rayls to a wallet](https://docs.rayls.com/docs/how-to-add-rayls-to-your-web3-wallet), [Enygma Public on testnet](https://docs.rayls.com/docs/try-enygma-public-on-testnet); [Public Chain press release](https://www.globenewswire.com/news-release/2026/05/01/3286052/0/en/Rayls-Launches-Public-Chain-Advancing-its-Mission-to-Bring-Global-Finance-Onchain.html)
- Endpoint docs: [Base](https://docs.base.org/base-chain/quickstart/connecting-to-base.md), [Avalanche](https://docs.avax.network/docs/rpcs)
- Axyl (Rayls protocol client): [repository](https://github.com/raylsnetwork/axyl), [EVM system-call documentation](https://github.com/raylsnetwork/axyl/blob/main/doc/crates/execution/evm.md), [ConsensusRegistry interface](https://github.com/raylsnetwork/axyl/blob/main/crates/execution/evm/src/system_calls.rs)
- EIPs: [7939](https://eips.ethereum.org/EIPS/eip-7939), [2537](https://eips.ethereum.org/EIPS/eip-2537), [4788](https://eips.ethereum.org/EIPS/eip-4788), [2935](https://eips.ethereum.org/EIPS/eip-2935), [7002](https://eips.ethereum.org/EIPS/eip-7002), [7251](https://eips.ethereum.org/EIPS/eip-7251)
- [Permit2 source](https://github.com/Uniswap/permit2), [Solidity immutables](https://docs.soliditylang.org/en/latest/contracts.html#constant-and-immutable-state-variables)
- [Uniswap Permit2 overview](https://developers.uniswap.org/docs/protocols/permit2/overview), [Base ecosystem contracts](https://docs.base.org/base-chain/network-information/ecosystem-contracts.md)
