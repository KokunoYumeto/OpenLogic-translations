#!/bin/bash
# fit_test_t.sh : fit_test.sh run in the test tree zt (see fit_testtree.sh) instead of z; same arguments, same result line,
# written to tb7/fittest/RESULTS_T.txt. Fork 1, 21 Dec 2026.
sed -e 's#/f/olp_lang_20261220/z/OpenLogic#/f/olp_lang_20261220/zt/OpenLogic#' -e 's#tb7/fittest/RESULTS.txt#tb7/fittest/RESULTS_T.txt#' \
  /f/olp_lang_20261220/tb7/gen/fit_test.sh > /tmp/fit_test_t_$$.sh
bash /tmp/fit_test_t_$$.sh "$@"; e=$?; rm -f /tmp/fit_test_t_$$.sh; exit $e
