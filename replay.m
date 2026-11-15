% Regenerate the 'Fig 3b', 'Fig 3c' and 'Fig 3d' sheets of the Source Data workbook of PMC9170737
% (Nature Communications 2022; https://doi.org/10.1038/s41467-022-30901-8). Runs in MATLAB and in
% GNU Octave.
%
% Each sheet:  grid = 0.04*rand(201,31) + sum_k A_k*sech(w_k*(row-r_k)) * sech(rate*(col-15))
% MATLAB's default generator (a fresh session, or rng('default')) is the Mersenne Twister seeded
% with 5489. Octave has no rng('default'), so the same state is loaded from
% mt19937_seed5489_state.txt (624 state words plus the position word); the first two draws are
% then 0.8147 and 0.9058, MATLAB's well-known first values. The three sheets are three
% consecutive rand(201,31) calls. Rows and columns below are 0-based, as in replay.py.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end

peaks = {[0.184 1.0 11.0], ...                                           % Fig 3b
         [0.205 1.0 27.5; 0.24 0.86 103.0], ...                          % Fig 3c
         [0.225 1.0 36.0; 0.23 0.86 106.5; 0.31 0.86 161.5]};            % Fig 3d
sheets = {'Fig 3b', 'Fig 3c', 'Fig 3d'};

f = dir('Nature-Communications-2022-*.csv');
pub = dlmread(f(1).name, ',', 1, 2);          % 603 x 31, skipping the header and 2 label columns
r = (0:200)'; c = 0:30;
colprof = 1 ./ cosh(((c < 15)*2.0 + (c >= 15)*0.8) .* (c - 15));

n_ok = 0; n_all = 0;
for k = 1:3
  noise = 0.04 * rand(201, 31);
  if k == 1, fprintf('first draws: %.4f %.4f\n', noise(1)/0.04, noise(2)/0.04); end
  p = peaks{k};
  sig = zeros(201, 1);
  for m = 1:size(p, 1)
    sig = sig + p(m,1) ./ cosh(p(m,2) * (r - p(m,3)));
  end
  gen = noise + sig * colprof;
  P = pub((k-1)*201 + (1:201), :);
  ok = abs(P - gen) <= 1e-15;
  fprintf('%s: %d of %d cells reproduced, max |diff| = %.2e\n', sheets{k}, nnz(ok), numel(ok), max(abs(P(:) - gen(:))));
  n_ok = n_ok + nnz(ok); n_all = n_all + numel(ok);
end
fprintf('%d of %d cells reproduced in MATLAB/Octave.\n', n_ok, n_all);
