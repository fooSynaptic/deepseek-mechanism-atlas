"""Draw the reading edition with the same grid, type and palette as the overview.

The source schematics remain available from the figure viewer. These plates
isolate one operation at a time and do not change the original research plots.
"""
import shutil
from xml.etree import ElementTree as ET

from .overview_figures import Plate, BLUE, TEAL, GOLD, INK, MUTED, PALE, MINT, SAND, LINE, GREY

COLORS = [(BLUE, PALE), (TEAL, MINT), (GOLD, SAND), (BLUE, PALE)]


def label(g, x, y, text, size=18, color=INK, weight=700):
    g.text(x, y, text, size, color, weight, 'middle')


def flow(topic, title, steps, caption):
    g = Plate(topic, title, 295)
    stride = 852 // len(steps)
    width = stride - 36
    for i, (head, note) in enumerate(steps):
        fg, bg = COLORS[i]
        x = 32 + stride*i
        g.rect(x, 120, width, 104, bg, 9)
        label(g, x+width/2, 161, head, 20, fg)
        label(g, x+width/2, 195, note, 17, INK, 400)
        if i < len(steps)-1:
            g.path(f'M{x+width+6} 172h23', arrow=True)
    g.text(32, 263, caption, 17, MUTED)
    return g


def lanes(topic, title, rows, caption):
    """Each row traces a distinct path or one stage of a computation."""
    height = 169 + len(rows)*93
    g = Plate(topic, title, height)
    for i, (key, left, right) in enumerate(rows):
        y = 116 + i*93
        fg, bg = COLORS[i]
        lines = key.split('\n')
        for line_no, line in enumerate(lines):
            offset = 44 + (line_no - (len(lines)-1)/2)*22
            g.text(32, y+offset, line, 16 if len(line) > 12 else 18, fg, 700)
        for x, pair in [(184, left), (538, right)]:
            g.rect(x, y, 310, 77, bg, 8)
            g.text(x+16, y+31, pair[0], 19, fg, 700)
            g.text(x+16, y+57, pair[1], 16, INK)
        g.path(f'M502 {y+38}h27', arrow=True)
    g.text(32, height-28, caption, 17, MUTED)
    return g


def tracks(topic, title, rows, caption):
    """A shared x position denotes the same token, layer or time slot."""
    height = 167 + 91*len(rows)
    g = Plate(topic, title, height)
    for i, (name, cells) in enumerate(rows):
        y = 116 + i*91
        g.text(32, y+40, name, 18, INK, 700)
        span = 652 / sum(n for n, _, _ in cells)
        x = 196
        for n, text, idx in cells:
            w = span*n
            fg, bg = COLORS[idx] if idx is not None else (MUTED, GREY)
            g.rect(x, y, w-5, 66, bg, 7)
            if text:
                label(g, x+(w-5)/2, y+40, text, 18, fg)
            x += w
    g.text(32, height-29, caption, 17, MUTED)
    return g


def routing():
    g = Plate('DeepSeek-V2 and DeepSeek-V3  /  Mixture of experts', 'What changes when the expert pool grows?', 436)
    for row, (name, total, active, shared, rule, fg, bg) in enumerate([
        ('DeepSeek-V2', 160, 6, 2, 'Softmax routing', BLUE, PALE),
        ('DeepSeek-V3', 256, 8, 1, 'Sigmoid scores with selection bias', TEAL, MINT),
    ]):
        y = 125 + 131*row
        g.text(32, y+32, name, 18, fg, 700)
        for j in range(total):
            on = j in [2, 48, 69, 111, 121, 156, 205, 233]
            g.rect(166 + (j%32)*9.6, y + (j//32)*11, 8, 9, fg if on else '#dae3ec', 2)
        g.text(493, y+19, f'{active} of {total} routed experts', 20, fg, 700)
        g.text(493, y+49, f'{shared} shared expert' + ('s' if shared > 1 else '') + ' always active', 17)
        g.text(493, y+78, rule, 17, MUTED)
    g.path('M32 368H848', LINE, 1)
    g.text(32, 407, 'Color marks one token’s route. DeepSeek-V3 mixes outputs with the original scores.', 16, INK)
    return g


def matrix():
    g = Plate('mHC  /  Residual mixing', 'Every row and every column sums to one', 418)
    for i, row in enumerate([[40,30,30], [20,50,30], [40,20,40]]):
        for j, n in enumerate(row):
            x, y = 32+j*95, 122+i*66
            g.rect(x,y,88,59,{20:PALE,30:'#c3d7fa',40:'#9bbdff',50:'#81affb'}[n],6)
            label(g,x+44,y+37,f'{n/100:.2f}',20)
        label(g,368,159+i*66,'1.00',19,TEAL)
        label(g,76+i*95,356,'1.00',19,TEAL)
    g.text(432, 159, 'Nonnegative entries', 21, BLUE, 700)
    g.text(432, 193, 'A row mixes incoming streams.', 18)
    g.text(432, 223, 'A column distributes one input.', 18)
    g.text(432, 275, 'Sinkhorn normalization', 21, TEAL, 700)
    g.text(432, 309, 'Alternate row and column scaling', 18)
    g.text(432, 339, 'to approach both constraints.', 18)
    g.text(32, 394, 'This example has three streams. The four-stream configuration uses a 4 × 4 matrix.', 17, MUTED)
    return g


def query_direction():
    g = Plate('DSA  /  Query and history', 'One query scans the keys of earlier positions', 350)
    g.rect(327, 113, 226, 55, PALE, 7)
    label(g, 440, 148, 'Query at step 9', 19, BLUE)
    for j in range(8):
        x = 32 + 103*j
        g.path(f'M440 169L{x+47} 227', MUTED, 1.7, True)
        g.rect(x, 232, 94, 53, MINT, 6)
        label(g, x+47, 265, f'Key {j+1}', 17, TEAL)
    g.text(32, 323, 'The query stays fixed. Each indexer head contributes to the score for each past position.', 17, MUTED)
    return g


def selection():
    g = Plate('DSA  /  Lightning Indexer', 'How scores become cache addresses', 384)
    scores = [0.3, 0.45, 0.92, 0.22, 0.72, 0.36, 0.15, 0.83]
    keep = sorted(range(len(scores)), key=scores.__getitem__, reverse=True)[:3]
    g.text(32, 134, 'Illustrative scores for query 9', 18, INK, 700)
    g.text(848, 134, 'Example with k = 3', 17, MUTED, 400, 'end')
    for j, score in enumerate(scores):
        x = 46 + j*103
        color = TEAL if j in keep else '#bdcfe8'
        g.rect(x, 263-score*98, 66, score*98, color, 5)
        label(g,x+33,252-score*98,f'{score:.2f}',16,TEAL if j in keep else MUTED)
        label(g,x+33,290,f'Key {j+1}',16,INK,400)
    g.path('M32 264H848',LINE,1)
    g.rect(32,311,816,51,MINT,7)
    label(g,440,343,'Keep positions 3, 5 and 8. Main attention reads their latent vectors.',18,TEAL)
    return g


def schedule():
    g = Plate('Index Share  /  FFFS', 'Skip one indexer call every four layers', 326)
    for j in range(8):
        x = 32+j*103
        share = j%4 == 3
        g.rect(x, 122, 94, 98, MINT if share else PALE, 8)
        label(g, x+47, 153, f'Layer {j+1}', 16, MUTED, 400)
        label(g, x+47, 191, 'Reuse' if share else 'Fresh', 19, TEAL if share else BLUE)
        if share:
            g.path(f'M{x-56} 225v20h103v-19', TEAL, 2, True)
    g.text(32, 291, 'Layers 4 and 8 reuse the preceding selection. All eight layers still compute attention.', 17, INK)
    return g


def taps():
    g = Plate('Engram  /  Short convolution',
              'Four taps span ten positions', 357)
    for i in range(10):
        x = 32+82*i
        on = i%3 == 0
        g.rect(x, 124, 73, 54, MINT if on else GREY, 7)
        label(g,x+36,158,'t' if i == 9 else f't − {9-i}',17,TEAL if on else MUTED)
        if on:
            g.path(f'M{x+36} 179V201L440 232',TEAL,1.8)
    g.rect(265,232,350,53,PALE,8)
    label(g,440,265,'Weighted sum at position t',19,BLUE)
    g.text(32, 326, 'Width 4 and dilation 3 give a span of 1 + (4 − 1) × 3 = 10 positions.', 17, MUTED)
    return g


def plates():
    return {
        'v3-moe-vs-v2': routing(),
        'mhc-doubly-stochastic-matrix': matrix(),
        'lightning-indexer-forward': selection(),
        'lightning-indexer-t-s-direction': query_direction(),
        'index-share-fffs': schedule(),
        'engram-01f-rf10-train-infer': lanes('Engram  /  Short convolution', 'The same four taps in training and decoding', [
            ('Training', ('Full sequence available', 'Use a causal convolution'), ('Compute positions together', 'Mask out future values')),
            ('Decoding', ('One new value at a time', 'Keep recent gated values'), ('Update the current position', 'Read t, t − 3, t − 6 and t − 9'))],
            'The same kernel covers ten positions. Only four of those positions supply values.'),
        'engram-01g-rf-one-position': taps(),

        'bbpe-encode-flow': flow('DeepSeek LLM  /  Encoding', 'From text to embedding rows', [
            ('Split', 'Letters and digits'), ('Encode', 'UTF-8 bytes'),
            ('Merge', 'By learned rank'), ('Look up', 'One row per ID')],
            'The tokenizer can emit 100,015 IDs. The embedding matrix reserves 102,400 rows.'),
        'v1-data-pipeline': flow('DeepSeek LLM  /  Data preparation', 'How raw documents become training tokens', [
            ('Deduplicate', 'Remove copies'), ('Filter', 'Select documents'),
            ('Remix', 'Adjust sources'), ('Tokenize', 'Byte-level BPE')],
            'The corpus contains roughly two trillion tokens, primarily in English and Chinese.'),
        'v1-v3-capability-timeline': lanes('Model families  /  Architecture', 'How the active model size changes', [
            ('DeepSeek LLM', ('Dense layers', '7B and 67B models'), ('Full feed-forward layer', 'All its weights serve each token')),
            ('DeepSeek-V2', ('236B parameters', 'MLA and sparse experts'), ('21B active per token', '6 of 160 routed experts')),
            ('DeepSeek-V3', ('671B parameters', 'Larger pool of experts'), ('37B active per token', '8 of 256 routed experts'))],
            'Model size determines the weights to store. Routing determines which experts run.'),
        'v1-v3-mla-evolution': lanes('Attention  /  Cache layout', 'What gets written for each token?', [
            ('DeepSeek LLM\n67B', ('Grouped-query attention', 'Eight KV heads'), ('Per-group keys and values', 'Query heads share a KV head')),
            ('DeepSeek-V2\nDeepSeek-V3', ('Latent attention', 'One shared projection'), ('512 + 64 components', 'Joint latent and positional key'))],
            'The query for the next token can read the saved state without recomputing the prefix.'),
        'mla-forward-flow': lanes('MLA  /  One attention layer', 'One hidden state takes three paths', [
            ('Content', ('Compress keys and values', 'Project into a joint latent'), ('Cache 512 components', 'Share across attention heads')),
            ('Position', ('Project a separate key', 'Apply the rotary transform'), ('Cache 64 components', 'Preserve positional information')),
            ('Query', ('Project the current token', 'Content and rotary components'), ('Score the cached history', 'Mix values and project output'))],
            'Only the first two paths persist. The next token supplies a new query.'),
        'mla-mode-switch': lanes('MLA  /  Inference', 'Two ways to read the same latent cache', [
            ('Prefill', ('Many queries together', 'Expand keys and values'), ('Use per-head products', 'Large matrix multiplications')),
            ('Decode', ('One query per sequence', 'Absorb the key projection'), ('Read the shared latent', 'Project after the weighted sum'))],
            'The serving kernel can change while the learned weights and saved representation stay fixed.'),
        'aux-loss-free-bias-update': lanes('MoE  /  Load balancing', 'Use the last batch to steer the next one', [
            ('Overloaded', ('Too many assignments', 'Count exceeds the target'), ('Reduce the bias by γ', 'Less likely to enter the top k')),
            ('Underused', ('Too few assignments', 'Count falls below the target'), ('Increase the bias by γ', 'More likely to enter the top k'))],
            'The bias affects expert selection. The original affinity scores determine the output weights.'),
        'moe-bal-loss-pipeline': flow('MoE  /  Sequence balance', 'A guard against routing one sequence too narrowly', [
            ('Route tokens', 'Choose experts with bias'), ('Measure usage', 'Count routes and scores'),
            ('Apply a penalty', 'Weight the balance loss')],
            'An expert with both a large share of assignments and high mean affinity raises the penalty.'),
        'hash-moe-evolution-chain': lanes('Feed-forward layers  /  Routing', 'How a token reaches its experts', [
            ('DeepSeek LLM', ('Dense feed-forward layer', 'One set of weights'), ('Same path for every token', 'No expert selection')),
            ('DeepSeek-V2\nDeepSeek-V3', ('Learned router', 'Read the hidden state'), ('Select routed experts', 'Also run shared experts')),
            ('DeepSeek-V4\nEarly layers', ('Hash routing', 'Read the token ID'), ('Look up expert IDs', 'Dispatch to those experts'))],
            'DeepSeek-V4 uses hash routing in shallow layers. Later layers can still route by hidden state.'),
        'hash-moe-routing': lanes('MoE  /  Dispatch', 'Where do the expert IDs come from?', [
            ('DeepSeek-V3', ('Hidden state', 'Score learned centroids'), ('Select by affinity + bias', 'Keep the unbiased gate scores')),
            ('DeepSeek-V4\nEarly layers', ('Token ID', 'Use a deterministic mapping'), ('Look up the selected IDs', 'Skip the centroid search'))],
            'Both paths dispatch tokens to experts and combine the results with the shared path.'),
        'hyper-connections': lanes('Residual streams  /  Hyper-Connections', 'What crosses the skip connection?', [
            ('Standard', ('One residual stream', 'Run attention or the FFN'), ('Add the input', 'One updated stream')),
            ('Pre-mix', ('Multiple incoming streams', 'Mix a sublayer input'), ('Run the same sublayer', 'Produce one update')),
            ('Post-mix', ('Distribute the update', 'Weight it for each stream'), ('Add mixed skip paths', 'Keep multiple output streams'))],
            'The mixing matrices change how information travels around the sublayer.'),
        'muon-optimizer': lanes('DeepSeek-V4  /  Optimizers', 'Which parameters receive a Muon update?', [
            ('Muon', ('Attention and FFN matrices', 'Build a momentum update'), ('Approximate the polar factor', '8 fast steps and 2 refinements')),
            ('Rescaling', ('Normalize the update', 'Use the matrix dimensions'), ('Match the update scale', 'RMS coefficient 0.18')),
            ('AdamW', ('Embeddings and output head', 'Also norms and mHC gates'), ('Adaptive update', 'Track first and second moments'))],
            'The two optimizers share a learning-rate schedule but transform gradients differently.'),
        'deepseek-r1-training-branch': lanes('DeepSeek-R1  /  Training paths', 'Two runs start from DeepSeek-V3-Base', [
            ('RL only', ('Reinforcement learning', 'Start from DeepSeek-V3-Base'), ('DeepSeek-R1-Zero', 'Check accuracy and format')),
            ('SFT and RL', ('Start with demonstrations', 'Then train with reasoning rewards'), ('DeepSeek-R1', 'Filtered samples and broader RL'))],
            'DeepSeek-R1-Zero contributes examples to the supervised stage of DeepSeek-R1.'),
        'deepseek-r1-training-pipeline': lanes('DeepSeek-R1  /  Post-training', 'Four stages turn examples into a reasoning policy', [
            ('1 · Cold start', ('Long reasoning examples', 'Curate a small initial set'), ('Supervised tuning', 'Teach a readable solution format')),
            ('2 · Reasoning', ('Sample candidate solutions', 'Check answers and language'), ('Policy update', 'Favor successful trajectories')),
            ('3 · Selection', ('Filter generated examples', '600K reasoning and 200K other'), ('Supervised tuning', 'Tune DeepSeek-V3-Base')),
            ('4 · Alignment', ('Broaden the prompt mix', 'Use checks and preferences'), ('Final policy update', 'Produce DeepSeek-R1'))],
            'The third stage turns selected trajectories into training examples for a fresh supervised run.'),
        'deepseek-r1-refinement-chain': flow('DeepSeek-R1  /  Rejection sampling', 'How a generated answer enters the training set', [
            ('Sample', 'Generate traces'), ('Check', 'Verify answers'),
            ('Refine', 'Improve clarity'), ('Mix', 'Build the SFT set')],
            'Filter samples from DeepSeek-R1-Zero, DeepSeek-V3 and intermediate runs.'),
        'rlvr-posttrain-branch': lanes('Post-training  /  Model families', 'What changes after DeepSeek-V3-Base?', [
            ('DeepSeek-R1', ('Verifiable tasks', 'Check solutions with rules'), ('Group-relative updates', 'Develop reasoning behavior')),
            ('DeepSeek-V3.1', ('Hybrid responses', 'Select a mode in the prompt'), ('Direct or extended answers', 'One checkpoint supports both')),
            ('DeepSeek-V3.2', ('Sparse attention', 'Choose a subset of history'), ('Hybrid post-training', 'Train both response modes'))],
            'The response mode and the attention mechanism affect different parts of a request.'),
        'grpo-vs-ppo': lanes('Policy optimization  /  Advantages', 'How does a response earn a positive advantage?', [
            ('PPO', ('Learn a value function', 'Estimate the expected return'), ('Compare with the return', 'A critic supplies the baseline')),
            ('GRPO', ('Sample a response group', 'Use the same prompt throughout'), ('Compare within the group', 'Center rewards on their mean'))],
            'A verifier or a learned reward model can supply scores. The baseline is a separate choice.'),
        'dsa-pipeline': lanes('DSA  /  Memory traffic', 'A small scan controls a larger read', [
            ('Indexer', ('Scan compact keys', 'Score every eligible position'), ('Keep up to 2,048 indices', 'Return addresses to attention')),
            ('Attention', ('Gather selected latents', 'Read the larger payloads'), ('Compute attention weights', 'Mix only the selected values'))],
            'During prefill, the indexer can still scan quadratically even when the main attention is sparse.'),
        'dsa-three-stage': flow('DSA  /  Sparse attention', 'Three stages of a sparse attention layer', [
            ('Score positions', 'Scan compact keys'), ('Select addresses', 'Keep the highest scores'),
            ('Attend', 'Read selected KV entries')], 'The indexer chooses addresses. The main query computes its own attention weights.'),
        'ess-dual-cache': lanes('ESS  /  Memory placement', 'What can move off the GPU?', [
            ('GPU', ('Keep compact index keys', 'Scan the entire eligible history'), ('Return selected indices', 'Up to 2,048 in this example')),
            ('Host', ('Store the full latent history', 'Check for GPU cache misses'), ('Copy missing records', 'Stage only the required entries')),
            ('GPU', ('Gather the selected rows', 'Combine hits and arrivals'), ('Compute latent attention', 'Produce the current output'))],
            'The index scan happens every step. Traffic on the host link depends on cache misses.'),
        'ess-kv-lineage-tree': lanes('Sparse retrieval  /  Serving', 'Two ways to reduce work after selection', [
            ('ESS', ('Keep index keys on the GPU', 'Offload latent payloads'), ('Fetch missing rows', 'Reduce resident memory')),
            ('Index Share', ('Save an earlier selection', 'Reuse its addresses'), ('Skip an index scan', 'Still run attention'))],
            'One technique changes where data lives. The other changes how often the model selects it.'),
        'gpu-sm-hierarchy': flow('GPU  /  Memory hierarchy', 'How a matrix tile reaches a compute unit', [
            ('HBM', 'Device memory'), ('L2 cache', 'Shared across SMs'),
            ('On-chip storage', 'Registers and SRAM'), ('Execution', 'CUDA or tensor cores')],
            'A streaming multiprocessor (SM) reuses data locally to limit traffic to device memory.'),
        'h2d-pipeline-serial': tracks('ESS  /  Transfer scheduling', 'When a copy stalls attention', [
            ('GPU work', [(2,'Select indices',0),(3,'Wait for data',None),(2,'Attend',1)]),
            ('Host link', [(2,'Idle',None),(3,'Copy missing records',2),(2,'Idle',None)])],
            'In this serial schedule, the full transfer time is visible to the decoder. Durations are illustrative.'),

        'csa-hca-evolution-chain': lanes('Attention  /  Long contexts', 'Where does compression happen?', [
            ('MLA', ('At each token', 'Compress the feature dimension'), ('One latent per position', 'Read the stored history')),
            ('DSA', ('At selection time', 'Rank compact keys'), ('Gather a subset', 'Read fewer full latents')),
            ('DeepSeek-V4', ('Across neighboring tokens', 'Form compressed records'), ('CSA or HCA', 'Add an exact recent window'))],
            'The number of records and the number of bytes per record can change independently.'),
        'v4-hetero-kv': tracks('DeepSeek-V4  /  Global and local KV', 'Two ways to store 128 older tokens', [
            ('CSA · 32 records', [(1,'',0) for _ in range(32)]),
            ('HCA · 128 to 1', [(32,'One record for the entire span',1)])],
            'CSA compresses 4 to 1 and ranks the records. HCA compresses 128 to 1 and reads them all.'),
        'csa-vs-csa2': lanes('DeepSeek-V4 and DeepSeek-V4.1-Flash  /  Sparse memory', 'Which layers rebuild the global cache?', [
            ('CSA', ('Compress four positions', 'Build separate indexer keys'), ('Select global records', 'Repeat in each CSA layer')),
            ('CSA2', ('A Full layer writes KV', 'Project indexer keys from KV'), ('Later layers share state', 'Rescore or reuse the selection'))],
            'The current layer always computes its own main query and local attention.'),
        'ced-inference-process': tracks('DeepSeek-V4.1-Flash  /  Causal encoder', 'Which layers process the whole prefix?', [
            ('Long prompt', [(20,'Encoder · layers 1–20',0),(20,'Project global KV from H20',None)]),
            ('Local replay', [(20,'Cached encoder states',None),(20,'Recover the recent window',2)]),
            ('New token', [(20,'Encoder · layers 1–20',0),(20,'Decoder · layers 21–40',1)])],
            'A long prefix needs only a bounded decoder replay. Each generated token runs all 40 layers.'),
        'csa2-inference-process': lanes('CSA2  /  Three layer modes', 'What can the next layer reuse?', [
            ('Full', ('Build the global cache', 'Project fresh indexer keys'), ('Select positions', 'Establish a candidate pool')),
            ('Reindex', ('Keep KV and indexer keys', 'Compute a new indexer query'), ('Rescore the pool', 'Choose a new set of 512')),
            ('Reuse', ('Keep the previous selection', 'Skip the indexer'), ('Run main attention', 'Use the current layer’s query'))],
            'In the decoder, 2,048 blocks of eight positions bound the search to 16,384 candidates.'),
        'kv-types-core-attention': lanes('Long contexts  /  Core attention', 'One query reads two kinds of history', [
            ('Global', ('Compressed history', 'Group older positions'), ('Retrieve global entries', 'Use the layer’s selection rule')),
            ('Local', ('Sliding window', 'Keep exact recent positions'), ('Read local keys and values', 'Preserve fine detail'))],
            'The layer computes attention over both sources. An unfinished group stays in the compressor.'),
        'mtp-draft-chain-depth': lanes('MTP  /  Prediction depth', 'Each proposal feeds the next prediction', [
            ('Depth 0', ('Run the backbone', 'Start at position t'), ('Shared output head', 'Predict token t + 1')),
            ('Depth 1', ('Fuse the first proposal', 'Use the backbone state'), ('First prediction block', 'Predict token t + 2')),
            ('Depth 2', ('Fuse the second proposal', 'Use the state from depth 1'), ('Second prediction block', 'Predict token t + 3'))],
            'This example unrolls two extra depths. Each step depends on the preceding token.'),
        'mtp-fusion-scheme': flow('MTP  /  Feature fusion', 'How a prediction block combines its inputs', [
            ('Normalize', 'State and embedding'), ('Concatenate', 'Project to model width'),
            ('Predict', 'Block and shared head')],
            'The input embedding represents the intermediate token. The output predicts the token after it.'),
        'mtp-speculative': lanes('DeepSeek-V3  /  Multi-token prediction', 'One module, two ways to supply the next token', [
            ('Training', ('Read the true next token', 'Use its shared embedding'), ('Predict a later token', 'Add an auxiliary training loss')),
            ('Decoding', ('Read a proposed token', 'Use the same embedding'), ('Extend the draft', 'Verify against the target model'))],
            'Training has access to the future sequence. At inference, a proposal can be rejected.'),
        'dspark-confidence-scheduler': flow('DSpark  /  Scheduling', 'How much of a draft should the target check?', [
            ('Calibrate', 'Estimate acceptance'), ('Measure load', 'Check batch throughput'),
            ('Choose a prefix', 'Budget verification work')],
            'A longer draft helps only when the expected extra output justifies the verification cost.'),
        'dspark-draft-target-parallel': lanes('DSpark  /  Draft and target', 'Who decides which tokens to emit?', [
            ('Training', ('Prepare a target policy', 'Optionally fine-tune on new data'), ('Distill a draft model', 'Learn to anticipate the target')),
            ('Serving', ('Draft a candidate block', 'Keep the target fixed'), ('Verify with the target', 'Retain the accepted prefix'))],
            'Draft quality affects efficiency. Verification determines which proposals survive.'),
        'dspark-semi-ar-draft': tracks('DSpark  /  Semi-autoregressive drafting', 'Which predictions can run together?', [
            ('Parallel pass', [(1,f'Slot {j}',0) for j in range(1,5)]),
            ('Refinement', [(1,'First',1),(1,'Use 1',1),(1,'Use 1–2',1),(1,'Use 1–3',1)]),
            ('Verification', [(4,'Score the candidate block with the target',2)])],
            'Four slots illustrate the dependency pattern. A lightweight head conditions each slot on its prefix.'),
        'dspark-speculative': flow('DSpark  /  Decoding', 'How a draft becomes verified output', [
            ('Draft', 'Propose several tokens'), ('Schedule', 'Choose a prefix length'),
            ('Verify', 'Apply the target policy')],
            'After a rejection, discard the remaining draft and use the target correction.'),
        'dsh-agent-model-boost': lanes('DeepSeek Harness  /  Agent loop', 'How a tool result reaches the next request', [
            ('Request', ('Read session events', 'Assemble context and tools'), ('Invoke a model adapter', 'Stream the response')),
            ('Action', ('Parse a tool call', 'Run the configured hooks'), ('Execute the tool', 'Capture its result')),
            ('Next turn', ('Append the event', 'Persist the session record'), ('Rebuild the context', 'Resume the model loop'))],
            'Replay can recover logged events. External side effects require their own safeguards.'),
        'dsh-architecture': flow('DeepSeek Harness  /  Runtime', 'How a profile assembles the runtime', [
            ('Entry point', 'Web, SDK or headless'), ('Shared context', 'Register plugin services'),
            ('Agent loop', 'Call models and tools')],
            'Profiles choose bundles and patches. Plugins share services, hooks and events through Cordis.'),
        'engram-00-series-lineage': lanes('Engram  /  Research directions', 'Three questions about conditional memory', [
            ('Placement', ('CXL pooling', 'Share large tables across nodes'), ('Measure transfer time', 'Can computation hide the read?')),
            ('Collisions', ('Engram-Nine', 'Separate common and rare keys'), ('Measure validation loss', 'Does a collision-free tier help?')),
            ('Vision', ('Tiny-Engram', 'Register a concept trigger'), ('Inspect the generated image', 'Does the edit stay localized?'))],
            'Each design uses a discrete key to choose a small part of a larger memory.'),
        'engram-01-sparsity-allocation': tracks('Engram  /  Capacity allocation', 'How much capacity should go to lookup?', [
            ('Pure MoE', [(100,'100% conditional computation',0)]),
            ('Example split', [(75,'75% experts',0),(25,'25% memory',1)])],
            'In the reported sweep, the best region assigned about 20–25% of sparse capacity to memory.'),
        'engram-01b-backbone-placement': flow('Engram  /  Layer placement', 'Where a memory lookup enters the backbone', [
            ('Embed', 'Input token IDs'), ('Engram', 'Selected layers'), ('Attention', 'Mix positions'), ('MoE', 'Route tokens')],
            'A memory residual augments selected blocks. The vocabulary embedding and output head remain.'),
        'engram-01c-forward-dataflow': lanes('Engram  /  Forward pass', 'How a fixed lookup becomes context dependent', [
            ('Address', ('Normalize token IDs', 'Form suffix n-grams'), ('Hash and gather', 'Read static embedding rows')),
            ('Gate', ('Project keys and values', 'Compare keys with hidden state'), ('Scale the values', 'Context controls the contribution')),
            ('Write back', ('Mix nearby gated values', 'Apply a short causal convolution'), ('Add the residual', 'Continue into attention'))],
            'The address depends on token IDs. The gate also sees the current hidden state.'),
        'engram-01d-multi-head-hash': lanes('Engram  /  Hash addressing', 'One n-gram selects several memory rows', [
            ('Head 1', ('Hash the suffix', 'Use the first hash function'), ('Read table 1', 'Gather one vector')),
            ('Head 2', ('Hash the same suffix', 'Use a different hash function'), ('Read table 2', 'Gather a second vector')),
            ('Combine', ('Collect all head outputs', 'Keep a fixed head order'), ('Concatenate the vectors', 'Project to keys and values'))],
            'A collision in one table need not repeat in the others. Two heads are shown for clarity.'),
        'engram-01e-residual-step78': flow('Engram  /  Memory residual', 'How the gated value returns to the backbone', [
            ('Filter', 'Norm, Conv1D and SiLU'), ('Add the skip', 'Retain the gated value'),
            ('Write back', 'Add to the hidden state')],
            'The short convolution mixes nearby positions. Each residual addition acts at one position.'),
        'engram-01h-rf-change-impact': lanes('Engram  /  Local context', 'What changes after the short convolution?', [
            ('Before', ('One gated memory value', 'Use the current position'), ('Independent update', 'No cross-position mixing here')),
            ('After', ('Four spaced memory values', 'Read t, t − 3, t − 6 and t − 9'), ('Local phrase context', 'Mix values across ten positions'))],
            'This span describes the memory branch. The hidden state can already carry longer context.'),
        'engram-02-cxl-pooling': lanes('Engram  /  CXL pooling', 'How two workers share an embedding table', [
            ('Worker A', ('Hash the current suffix', 'Compute offsets on node A'), ('Read the shared pool', 'Stage rows for GPU A')),
            ('Worker B', ('Hash another suffix', 'Compute offsets on node B'), ('Read the same pool', 'Stage rows for GPU B'))],
            'Each worker fetches only its selected rows. The full table can live outside both GPUs.'),
        'engram-02b-cxl-hardware-topology': flow('Engram  /  Memory hierarchy', 'Where can an embedding row live?', [
            ('GPU HBM', 'Stage working rows'), ('Host DRAM', 'Cache frequent rows'), ('CXL pool', 'Share the full table')],
            'On a miss, the request moves outward. The selected data returns to the GPU for computation.'),
        'engram-02c-cxl-cache-access': tracks('Engram  /  Prefetch', 'When can a lookup finish before its layer?', [
            ('GPU', [(5,'Run preceding layers',0),(2,'Use rows',1)]),
            ('Memory', [(1,'Hash',2),(3,'Fetch rows',2),(1,'Stage',2),(2,'Ready',1)])],
            'Illustrative timing. A lookup stalls the GPU if its rows arrive after the consuming layer starts.'),
        'engram-03-hot-cold-tier': lanes('Engram-Nine  /  Memory tiers', 'Do the most frequent keys need unique rows?', [
            ('Hot tier', ('Frequent n-grams', 'Use a perfect hash'), ('Dedicated rows', 'No collisions among hot keys')),
            ('Cold tier', ('Long-tail n-grams', 'Use several hash functions'), ('Shared rows', 'Different keys can collide'))],
            'The early hot-tier advantage can reverse during training. Compare the tiers at equal capacity.'),
        'engram-04-tiny-engram-vision': lanes('Tiny-Engram  /  Visual concepts', 'Which prompt positions receive a memory update?', [
            ('Trigger', ('Match a registered phrase', 'Look up its concept vector'), ('Add a local residual', 'Modify the matching positions')),
            ('Other words', ('No matching trigger', 'Skip concept retrieval'), ('Keep the original state', 'Preserve the surrounding text'))],
            'Both paths pass their conditioning to the same frozen image generator.'),
    }


def render(root):
    figures = plates()
    for path in sorted(root.rglob('*.svg')):
        if path.parent.name == 'details' or path.stem not in figures:
            continue
        source = ET.parse(path).getroot()
        if source.find('.//{*}text[@class="plate-label"]') is not None:
            continue
        # Tensor-level reference drawings stay accessible without cluttering the chapter.
        if len(source.findall('.//{*}text')) > 20 or path.stem == 'mla-forward-flow':
            detail = root / 'details' / path.name
            detail.parent.mkdir(exist_ok=True)
            shutil.copyfile(path, detail)
        figures[path.stem].write(path.resolve())
