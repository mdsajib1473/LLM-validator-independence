# Exploratory analysis: risk-coverage, agreement and R4

EXPLORATORY. Everything in this report was designed after seeing the sizing results (config/exploratory_notes.md). None of it is pre-registered, and none of it changes the pre-registered verdicts in results/sizing/sizing_report.md.

Data, composition types, member sets (126-subset cap, seed 2027) and the adversary rule are those of the sizing study. Bangla is reported with phi4 (sizing roster, 10 builds) and without phi4 (9 builds, member sets redrawn with the same rules). English tasks use the sizing roster.

## 1. Risk-coverage of quorum (exploratory)

Coverage: P(quorum reached). Selective accuracy: P(correct given quorum). Wrong accept: P(wrong label reaches quorum). 95% CIs from 1000 item bootstrap resamples, seed 2027.

| Task | Type | f | n | q | Coverage (95% CI) | Selective accuracy (95% CI) | Wrong accept (95% CI) |
|---|---|---|---|---|---|---|---|
| mnli_en | replicas | 0 | 3 | 2 | 1.000 (0.999 to 1.000) | 0.687 (0.671 to 0.704) | 0.313 (0.296 to 0.329) |
| mnli_en | replicas | 0 | 3 | 3 | 0.984 (0.982 to 0.987) | 0.691 (0.674 to 0.708) | 0.304 (0.288 to 0.321) |
| mnli_en | replicas | 0 | 5 | 3 | 1.000 (1.000 to 1.000) | 0.686 (0.670 to 0.703) | 0.314 (0.297 to 0.330) |
| mnli_en | replicas | 0 | 5 | 4 | 0.994 (0.993 to 0.996) | 0.687 (0.671 to 0.704) | 0.311 (0.294 to 0.327) |
| mnli_en | replicas | 0 | 5 | 5 | 0.976 (0.972 to 0.979) | 0.691 (0.674 to 0.708) | 0.301 (0.285 to 0.318) |
| mnli_en | replicas | 0 | 7 | 4 | 1.000 (1.000 to 1.000) | 0.686 (0.670 to 0.704) | 0.314 (0.296 to 0.330) |
| mnli_en | replicas | 0 | 7 | 5 | 0.997 (0.995 to 0.998) | 0.687 (0.671 to 0.705) | 0.312 (0.294 to 0.328) |
| mnli_en | replicas | 0 | 7 | 6 | 0.987 (0.984 to 0.990) | 0.689 (0.673 to 0.707) | 0.307 (0.290 to 0.323) |
| mnli_en | replicas | 0 | 7 | 7 | 0.967 (0.961 to 0.972) | 0.693 (0.677 to 0.711) | 0.296 (0.279 to 0.313) |
| mnli_en | replicas | 0 | 9 | 5 | 1.000 (1.000 to 1.000) | 0.674 (0.657 to 0.693) | 0.326 (0.307 to 0.343) |
| mnli_en | replicas | 0 | 9 | 6 | 0.998 (0.998 to 0.999) | 0.675 (0.657 to 0.693) | 0.325 (0.307 to 0.342) |
| mnli_en | replicas | 0 | 9 | 7 | 0.993 (0.990 to 0.996) | 0.676 (0.658 to 0.693) | 0.322 (0.304 to 0.339) |
| mnli_en | replicas | 0 | 9 | 8 | 0.981 (0.977 to 0.986) | 0.678 (0.661 to 0.696) | 0.316 (0.299 to 0.333) |
| mnli_en | replicas | 0 | 9 | 9 | 0.958 (0.951 to 0.965) | 0.683 (0.665 to 0.701) | 0.304 (0.286 to 0.321) |
| mnli_en | replicas | 1 | 3 | 2 | 1.000 (0.999 to 1.000) | 0.680 (0.664 to 0.697) | 0.319 (0.303 to 0.336) |
| mnli_en | replicas | 1 | 5 | 3 | 1.000 (0.999 to 1.000) | 0.678 (0.661 to 0.695) | 0.322 (0.305 to 0.338) |
| mnli_en | replicas | 1 | 5 | 4 | 0.988 (0.986 to 0.991) | 0.678 (0.661 to 0.695) | 0.319 (0.302 to 0.335) |
| mnli_en | replicas | 1 | 7 | 4 | 1.000 (0.999 to 1.000) | 0.683 (0.667 to 0.701) | 0.316 (0.299 to 0.333) |
| mnli_en | replicas | 1 | 7 | 5 | 0.994 (0.993 to 0.996) | 0.683 (0.667 to 0.701) | 0.315 (0.297 to 0.331) |
| mnli_en | replicas | 1 | 7 | 6 | 0.981 (0.977 to 0.984) | 0.683 (0.667 to 0.701) | 0.311 (0.293 to 0.327) |
| mnli_en | replicas | 1 | 9 | 5 | 1.000 (1.000 to 1.000) | 0.686 (0.669 to 0.703) | 0.314 (0.296 to 0.331) |
| mnli_en | replicas | 1 | 9 | 6 | 0.997 (0.995 to 0.998) | 0.686 (0.669 to 0.703) | 0.313 (0.296 to 0.330) |
| mnli_en | replicas | 1 | 9 | 7 | 0.990 (0.987 to 0.992) | 0.686 (0.669 to 0.703) | 0.311 (0.294 to 0.327) |
| mnli_en | replicas | 1 | 9 | 8 | 0.974 (0.969 to 0.979) | 0.686 (0.670 to 0.704) | 0.306 (0.289 to 0.322) |
| mnli_en | same_family | 0 | 3 | 2 | 0.999 (0.997 to 1.000) | 0.780 (0.754 to 0.806) | 0.220 (0.194 to 0.246) |
| mnli_en | same_family | 0 | 3 | 3 | 0.809 (0.784 to 0.834) | 0.864 (0.839 to 0.887) | 0.110 (0.091 to 0.130) |
| mnli_en | same_family | 1 | 3 | 2 | 1.000 (1.000 to 1.000) | 0.620 (0.601 to 0.640) | 0.380 (0.360 to 0.400) |
| mnli_en | cross_family | 0 | 3 | 2 | 0.966 (0.961 to 0.971) | 0.752 (0.732 to 0.774) | 0.240 (0.218 to 0.259) |
| mnli_en | cross_family | 0 | 3 | 3 | 0.461 (0.440 to 0.481) | 0.842 (0.816 to 0.868) | 0.073 (0.061 to 0.085) |
| mnli_en | cross_family | 0 | 5 | 3 | 0.960 (0.950 to 0.969) | 0.798 (0.777 to 0.821) | 0.194 (0.171 to 0.214) |
| mnli_en | cross_family | 0 | 5 | 4 | 0.662 (0.638 to 0.688) | 0.847 (0.822 to 0.873) | 0.101 (0.084 to 0.119) |
| mnli_en | cross_family | 0 | 5 | 5 | 0.285 (0.259 to 0.308) | 0.880 (0.845 to 0.909) | 0.034 (0.025 to 0.045) |
| mnli_en | cross_family | 1 | 3 | 2 | 1.000 (1.000 to 1.000) | 0.502 (0.483 to 0.523) | 0.498 (0.477 to 0.517) |
| mnli_en | cross_family | 1 | 5 | 3 | 0.961 (0.955 to 0.967) | 0.660 (0.637 to 0.686) | 0.327 (0.302 to 0.349) |
| mnli_en | cross_family | 1 | 5 | 4 | 0.451 (0.428 to 0.474) | 0.683 (0.648 to 0.720) | 0.143 (0.125 to 0.161) |
| mnli_en | mixed | 0 | 3 | 2 | 0.972 (0.968 to 0.976) | 0.718 (0.699 to 0.738) | 0.274 (0.255 to 0.293) |
| mnli_en | mixed | 0 | 3 | 3 | 0.567 (0.550 to 0.583) | 0.815 (0.792 to 0.839) | 0.105 (0.092 to 0.118) |
| mnli_en | mixed | 0 | 5 | 3 | 0.964 (0.958 to 0.970) | 0.764 (0.744 to 0.787) | 0.228 (0.205 to 0.248) |
| mnli_en | mixed | 0 | 5 | 4 | 0.668 (0.649 to 0.687) | 0.822 (0.798 to 0.847) | 0.119 (0.102 to 0.135) |
| mnli_en | mixed | 0 | 5 | 5 | 0.357 (0.335 to 0.379) | 0.863 (0.834 to 0.889) | 0.049 (0.039 to 0.060) |
| mnli_en | mixed | 0 | 7 | 4 | 0.960 (0.952 to 0.968) | 0.781 (0.760 to 0.805) | 0.210 (0.188 to 0.231) |
| mnli_en | mixed | 0 | 7 | 5 | 0.751 (0.731 to 0.771) | 0.826 (0.803 to 0.851) | 0.131 (0.112 to 0.149) |
| mnli_en | mixed | 0 | 7 | 6 | 0.510 (0.485 to 0.535) | 0.849 (0.821 to 0.876) | 0.077 (0.063 to 0.092) |
| mnli_en | mixed | 0 | 7 | 7 | 0.265 (0.242 to 0.289) | 0.885 (0.851 to 0.914) | 0.030 (0.022 to 0.040) |
| mnli_en | mixed | 0 | 9 | 5 | 0.958 (0.949 to 0.968) | 0.788 (0.765 to 0.813) | 0.203 (0.179 to 0.225) |
| mnli_en | mixed | 0 | 9 | 6 | 0.796 (0.775 to 0.818) | 0.829 (0.805 to 0.854) | 0.136 (0.116 to 0.156) |
| mnli_en | mixed | 0 | 9 | 7 | 0.623 (0.595 to 0.651) | 0.846 (0.817 to 0.873) | 0.096 (0.079 to 0.115) |
| mnli_en | mixed | 0 | 9 | 8 | 0.404 (0.376 to 0.432) | 0.857 (0.825 to 0.889) | 0.058 (0.045 to 0.072) |
| mnli_en | mixed | 0 | 9 | 9 | 0.217 (0.193 to 0.242) | 0.902 (0.862 to 0.936) | 0.021 (0.013 to 0.031) |
| mnli_en | mixed | 1 | 5 | 3 | 0.967 (0.962 to 0.971) | 0.639 (0.619 to 0.663) | 0.349 (0.326 to 0.369) |
| mnli_en | mixed | 1 | 5 | 4 | 0.537 (0.519 to 0.556) | 0.686 (0.656 to 0.718) | 0.169 (0.151 to 0.186) |
| mnli_en | mixed | 1 | 7 | 4 | 0.959 (0.952 to 0.966) | 0.703 (0.680 to 0.729) | 0.285 (0.259 to 0.307) |
| mnli_en | mixed | 1 | 7 | 5 | 0.654 (0.634 to 0.673) | 0.745 (0.717 to 0.775) | 0.167 (0.146 to 0.186) |
| mnli_en | mixed | 1 | 7 | 6 | 0.360 (0.337 to 0.384) | 0.739 (0.699 to 0.778) | 0.094 (0.079 to 0.110) |
| mnli_en | mixed | 1 | 9 | 5 | 0.957 (0.947 to 0.965) | 0.734 (0.710 to 0.761) | 0.254 (0.228 to 0.278) |
| mnli_en | mixed | 1 | 9 | 6 | 0.737 (0.716 to 0.759) | 0.775 (0.748 to 0.804) | 0.166 (0.144 to 0.185) |
| mnli_en | mixed | 1 | 9 | 7 | 0.496 (0.470 to 0.521) | 0.779 (0.744 to 0.813) | 0.109 (0.092 to 0.128) |
| mnli_en | mixed | 1 | 9 | 8 | 0.279 (0.253 to 0.304) | 0.763 (0.717 to 0.805) | 0.066 (0.053 to 0.081) |
| snli_en | replicas | 0 | 3 | 2 | 1.000 (1.000 to 1.000) | 0.696 (0.678 to 0.715) | 0.304 (0.285 to 0.322) |
| snli_en | replicas | 0 | 3 | 3 | 0.985 (0.983 to 0.987) | 0.699 (0.681 to 0.718) | 0.296 (0.278 to 0.314) |
| snli_en | replicas | 0 | 5 | 3 | 1.000 (1.000 to 1.000) | 0.698 (0.680 to 0.717) | 0.302 (0.283 to 0.320) |
| snli_en | replicas | 0 | 5 | 4 | 0.995 (0.993 to 0.996) | 0.700 (0.682 to 0.719) | 0.299 (0.280 to 0.316) |
| snli_en | replicas | 0 | 5 | 5 | 0.976 (0.972 to 0.979) | 0.704 (0.686 to 0.723) | 0.289 (0.270 to 0.307) |
| snli_en | replicas | 0 | 7 | 4 | 1.000 (1.000 to 1.000) | 0.706 (0.688 to 0.725) | 0.294 (0.275 to 0.312) |
| snli_en | replicas | 0 | 7 | 5 | 0.997 (0.996 to 0.998) | 0.707 (0.688 to 0.726) | 0.292 (0.273 to 0.310) |
| snli_en | replicas | 0 | 7 | 6 | 0.990 (0.987 to 0.992) | 0.709 (0.691 to 0.728) | 0.288 (0.269 to 0.306) |
| snli_en | replicas | 0 | 7 | 7 | 0.968 (0.963 to 0.973) | 0.714 (0.696 to 0.733) | 0.277 (0.258 to 0.294) |
| snli_en | replicas | 0 | 9 | 5 | 1.000 (1.000 to 1.000) | 0.700 (0.681 to 0.719) | 0.300 (0.281 to 0.319) |
| snli_en | replicas | 0 | 9 | 6 | 0.999 (0.998 to 1.000) | 0.700 (0.681 to 0.719) | 0.300 (0.280 to 0.319) |
| snli_en | replicas | 0 | 9 | 7 | 0.994 (0.991 to 0.996) | 0.700 (0.682 to 0.720) | 0.298 (0.278 to 0.316) |
| snli_en | replicas | 0 | 9 | 8 | 0.984 (0.980 to 0.988) | 0.703 (0.685 to 0.723) | 0.292 (0.272 to 0.310) |
| snli_en | replicas | 0 | 9 | 9 | 0.958 (0.951 to 0.965) | 0.710 (0.690 to 0.730) | 0.278 (0.258 to 0.296) |
| snli_en | replicas | 1 | 3 | 2 | 1.000 (1.000 to 1.000) | 0.684 (0.666 to 0.703) | 0.316 (0.297 to 0.334) |
| snli_en | replicas | 1 | 5 | 3 | 1.000 (1.000 to 1.000) | 0.689 (0.670 to 0.708) | 0.311 (0.292 to 0.329) |
| snli_en | replicas | 1 | 5 | 4 | 0.988 (0.986 to 0.991) | 0.688 (0.670 to 0.707) | 0.308 (0.290 to 0.326) |
| snli_en | replicas | 1 | 7 | 4 | 1.000 (1.000 to 1.000) | 0.700 (0.682 to 0.718) | 0.300 (0.282 to 0.318) |
| snli_en | replicas | 1 | 7 | 5 | 0.995 (0.993 to 0.997) | 0.700 (0.682 to 0.719) | 0.299 (0.280 to 0.317) |
| snli_en | replicas | 1 | 7 | 6 | 0.982 (0.979 to 0.985) | 0.699 (0.681 to 0.719) | 0.295 (0.276 to 0.313) |
| snli_en | replicas | 1 | 9 | 5 | 1.000 (1.000 to 1.000) | 0.708 (0.690 to 0.727) | 0.292 (0.273 to 0.310) |
| snli_en | replicas | 1 | 9 | 6 | 0.997 (0.995 to 0.998) | 0.708 (0.690 to 0.727) | 0.291 (0.272 to 0.309) |
| snli_en | replicas | 1 | 9 | 7 | 0.992 (0.989 to 0.994) | 0.708 (0.690 to 0.727) | 0.290 (0.271 to 0.307) |
| snli_en | replicas | 1 | 9 | 8 | 0.976 (0.971 to 0.980) | 0.708 (0.690 to 0.728) | 0.285 (0.266 to 0.303) |
| snli_en | same_family | 0 | 3 | 2 | 1.000 (1.000 to 1.000) | 0.811 (0.788 to 0.837) | 0.189 (0.163 to 0.212) |
| snli_en | same_family | 0 | 3 | 3 | 0.863 (0.842 to 0.884) | 0.873 (0.851 to 0.894) | 0.110 (0.091 to 0.129) |
| snli_en | same_family | 1 | 3 | 2 | 1.000 (1.000 to 1.000) | 0.623 (0.604 to 0.644) | 0.377 (0.356 to 0.396) |
| snli_en | cross_family | 0 | 3 | 2 | 0.988 (0.985 to 0.991) | 0.711 (0.688 to 0.734) | 0.286 (0.263 to 0.308) |
| snli_en | cross_family | 0 | 3 | 3 | 0.488 (0.468 to 0.508) | 0.779 (0.749 to 0.810) | 0.108 (0.092 to 0.122) |
| snli_en | cross_family | 0 | 5 | 3 | 0.989 (0.983 to 0.994) | 0.735 (0.709 to 0.763) | 0.262 (0.234 to 0.287) |
| snli_en | cross_family | 0 | 5 | 4 | 0.695 (0.672 to 0.718) | 0.780 (0.751 to 0.811) | 0.153 (0.131 to 0.172) |
| snli_en | cross_family | 0 | 5 | 5 | 0.318 (0.295 to 0.342) | 0.797 (0.758 to 0.837) | 0.065 (0.051 to 0.077) |
| snli_en | cross_family | 1 | 3 | 2 | 1.000 (1.000 to 1.000) | 0.490 (0.469 to 0.512) | 0.510 (0.488 to 0.531) |
| snli_en | cross_family | 1 | 5 | 3 | 0.985 (0.980 to 0.989) | 0.620 (0.594 to 0.647) | 0.374 (0.348 to 0.399) |
| snli_en | cross_family | 1 | 5 | 4 | 0.502 (0.480 to 0.526) | 0.608 (0.571 to 0.648) | 0.197 (0.175 to 0.218) |
| snli_en | mixed | 0 | 3 | 2 | 0.991 (0.989 to 0.993) | 0.705 (0.685 to 0.727) | 0.292 (0.271 to 0.312) |
| snli_en | mixed | 0 | 3 | 3 | 0.584 (0.568 to 0.599) | 0.775 (0.748 to 0.803) | 0.131 (0.116 to 0.146) |
| snli_en | mixed | 0 | 5 | 3 | 0.990 (0.987 to 0.993) | 0.732 (0.708 to 0.755) | 0.266 (0.242 to 0.289) |
| snli_en | mixed | 0 | 5 | 4 | 0.701 (0.683 to 0.720) | 0.776 (0.750 to 0.804) | 0.157 (0.138 to 0.175) |
| snli_en | mixed | 0 | 5 | 5 | 0.372 (0.350 to 0.393) | 0.802 (0.768 to 0.836) | 0.073 (0.060 to 0.086) |
| snli_en | mixed | 0 | 7 | 4 | 0.990 (0.985 to 0.994) | 0.743 (0.718 to 0.769) | 0.255 (0.230 to 0.280) |
| snli_en | mixed | 0 | 7 | 5 | 0.791 (0.773 to 0.809) | 0.775 (0.748 to 0.802) | 0.178 (0.156 to 0.199) |
| snli_en | mixed | 0 | 7 | 6 | 0.539 (0.514 to 0.565) | 0.797 (0.767 to 0.828) | 0.109 (0.092 to 0.126) |
| snli_en | mixed | 0 | 7 | 7 | 0.277 (0.255 to 0.299) | 0.812 (0.770 to 0.854) | 0.052 (0.040 to 0.064) |
| snli_en | mixed | 0 | 9 | 5 | 0.990 (0.983 to 0.995) | 0.747 (0.721 to 0.773) | 0.250 (0.224 to 0.277) |
| snli_en | mixed | 0 | 9 | 6 | 0.854 (0.835 to 0.873) | 0.775 (0.749 to 0.803) | 0.192 (0.168 to 0.215) |
| snli_en | mixed | 0 | 9 | 7 | 0.649 (0.622 to 0.676) | 0.791 (0.760 to 0.822) | 0.136 (0.115 to 0.155) |
| snli_en | mixed | 0 | 9 | 8 | 0.432 (0.403 to 0.460) | 0.809 (0.775 to 0.845) | 0.082 (0.066 to 0.098) |
| snli_en | mixed | 0 | 9 | 9 | 0.225 (0.203 to 0.249) | 0.815 (0.768 to 0.864) | 0.042 (0.030 to 0.053) |
| snli_en | mixed | 1 | 5 | 3 | 0.988 (0.985 to 0.991) | 0.623 (0.599 to 0.646) | 0.373 (0.350 to 0.396) |
| snli_en | mixed | 1 | 5 | 4 | 0.563 (0.545 to 0.581) | 0.639 (0.606 to 0.674) | 0.203 (0.183 to 0.223) |
| snli_en | mixed | 1 | 7 | 4 | 0.986 (0.982 to 0.990) | 0.673 (0.648 to 0.700) | 0.322 (0.296 to 0.347) |
| snli_en | mixed | 1 | 7 | 5 | 0.693 (0.673 to 0.713) | 0.694 (0.661 to 0.725) | 0.212 (0.189 to 0.235) |
| snli_en | mixed | 1 | 7 | 6 | 0.388 (0.365 to 0.411) | 0.663 (0.621 to 0.706) | 0.131 (0.112 to 0.148) |
| snli_en | mixed | 1 | 9 | 5 | 0.987 (0.982 to 0.992) | 0.705 (0.679 to 0.733) | 0.291 (0.263 to 0.317) |
| snli_en | mixed | 1 | 9 | 6 | 0.780 (0.761 to 0.799) | 0.721 (0.691 to 0.752) | 0.218 (0.193 to 0.242) |
| snli_en | mixed | 1 | 9 | 7 | 0.540 (0.514 to 0.568) | 0.714 (0.678 to 0.752) | 0.154 (0.133 to 0.175) |
| snli_en | mixed | 1 | 9 | 8 | 0.296 (0.272 to 0.320) | 0.682 (0.632 to 0.732) | 0.094 (0.077 to 0.110) |
| xnli_bn | replicas | 0 | 3 | 2 | 0.991 (0.988 to 0.993) | 0.546 (0.522 to 0.568) | 0.450 (0.428 to 0.473) |
| xnli_bn | replicas | 0 | 3 | 3 | 0.973 (0.969 to 0.976) | 0.547 (0.524 to 0.570) | 0.440 (0.418 to 0.463) |
| xnli_bn | replicas | 0 | 5 | 3 | 0.990 (0.987 to 0.993) | 0.546 (0.522 to 0.568) | 0.450 (0.428 to 0.473) |
| xnli_bn | replicas | 0 | 5 | 4 | 0.983 (0.980 to 0.987) | 0.546 (0.523 to 0.569) | 0.446 (0.425 to 0.469) |
| xnli_bn | replicas | 0 | 5 | 5 | 0.960 (0.955 to 0.965) | 0.548 (0.524 to 0.571) | 0.434 (0.412 to 0.456) |
| xnli_bn | replicas | 0 | 7 | 4 | 0.988 (0.984 to 0.991) | 0.548 (0.524 to 0.571) | 0.446 (0.424 to 0.470) |
| xnli_bn | replicas | 0 | 7 | 5 | 0.984 (0.980 to 0.987) | 0.549 (0.524 to 0.572) | 0.444 (0.421 to 0.468) |
| xnli_bn | replicas | 0 | 7 | 6 | 0.974 (0.969 to 0.978) | 0.549 (0.525 to 0.573) | 0.439 (0.417 to 0.462) |
| xnli_bn | replicas | 0 | 7 | 7 | 0.946 (0.940 to 0.952) | 0.552 (0.528 to 0.576) | 0.424 (0.402 to 0.447) |
| xnli_bn | replicas | 0 | 9 | 5 | 0.984 (0.979 to 0.989) | 0.541 (0.517 to 0.565) | 0.452 (0.428 to 0.475) |
| xnli_bn | replicas | 0 | 9 | 6 | 0.983 (0.978 to 0.987) | 0.541 (0.517 to 0.566) | 0.451 (0.427 to 0.474) |
| xnli_bn | replicas | 0 | 9 | 7 | 0.976 (0.970 to 0.980) | 0.542 (0.518 to 0.566) | 0.447 (0.424 to 0.470) |
| xnli_bn | replicas | 0 | 9 | 8 | 0.964 (0.957 to 0.970) | 0.543 (0.519 to 0.567) | 0.440 (0.418 to 0.464) |
| xnli_bn | replicas | 0 | 9 | 9 | 0.929 (0.920 to 0.937) | 0.546 (0.521 to 0.571) | 0.422 (0.400 to 0.445) |
| xnli_bn | replicas | 1 | 3 | 2 | 0.986 (0.983 to 0.988) | 0.535 (0.512 to 0.557) | 0.458 (0.437 to 0.481) |
| xnli_bn | replicas | 1 | 5 | 3 | 0.989 (0.986 to 0.992) | 0.541 (0.518 to 0.563) | 0.454 (0.432 to 0.477) |
| xnli_bn | replicas | 1 | 5 | 4 | 0.976 (0.972 to 0.980) | 0.539 (0.515 to 0.561) | 0.450 (0.429 to 0.473) |
| xnli_bn | replicas | 1 | 7 | 4 | 0.988 (0.984 to 0.991) | 0.549 (0.525 to 0.571) | 0.446 (0.424 to 0.469) |
| xnli_bn | replicas | 1 | 7 | 5 | 0.982 (0.979 to 0.986) | 0.548 (0.524 to 0.571) | 0.444 (0.422 to 0.468) |
| xnli_bn | replicas | 1 | 7 | 6 | 0.965 (0.959 to 0.969) | 0.545 (0.521 to 0.568) | 0.439 (0.417 to 0.462) |
| xnli_bn | replicas | 1 | 9 | 5 | 0.986 (0.982 to 0.990) | 0.547 (0.523 to 0.570) | 0.447 (0.424 to 0.471) |
| xnli_bn | replicas | 1 | 9 | 6 | 0.983 (0.979 to 0.987) | 0.546 (0.522 to 0.570) | 0.446 (0.423 to 0.470) |
| xnli_bn | replicas | 1 | 9 | 7 | 0.976 (0.971 to 0.980) | 0.546 (0.521 to 0.570) | 0.443 (0.421 to 0.467) |
| xnli_bn | replicas | 1 | 9 | 8 | 0.955 (0.948 to 0.961) | 0.542 (0.518 to 0.566) | 0.437 (0.415 to 0.461) |
| xnli_bn | same_family | 0 | 3 | 2 | 0.997 (0.993 to 1.000) | 0.582 (0.550 to 0.612) | 0.417 (0.387 to 0.448) |
| xnli_bn | same_family | 0 | 3 | 3 | 0.749 (0.721 to 0.774) | 0.630 (0.596 to 0.665) | 0.277 (0.250 to 0.304) |
| xnli_bn | same_family | 1 | 3 | 2 | 0.996 (0.995 to 0.998) | 0.470 (0.446 to 0.494) | 0.528 (0.504 to 0.552) |
| xnli_bn | cross_family | 0 | 3 | 2 | 0.936 (0.929 to 0.942) | 0.555 (0.526 to 0.581) | 0.416 (0.393 to 0.443) |
| xnli_bn | cross_family | 0 | 3 | 3 | 0.492 (0.469 to 0.512) | 0.611 (0.575 to 0.646) | 0.191 (0.172 to 0.210) |
| xnli_bn | cross_family | 0 | 5 | 3 | 0.901 (0.886 to 0.915) | 0.569 (0.536 to 0.597) | 0.388 (0.361 to 0.418) |
| xnli_bn | cross_family | 0 | 5 | 4 | 0.608 (0.580 to 0.633) | 0.611 (0.573 to 0.647) | 0.236 (0.213 to 0.261) |
| xnli_bn | cross_family | 0 | 5 | 5 | 0.328 (0.301 to 0.353) | 0.685 (0.639 to 0.730) | 0.103 (0.086 to 0.120) |
| xnli_bn | cross_family | 1 | 3 | 2 | 0.970 (0.967 to 0.974) | 0.388 (0.363 to 0.411) | 0.594 (0.571 to 0.618) |
| xnli_bn | cross_family | 1 | 5 | 3 | 0.932 (0.923 to 0.941) | 0.460 (0.431 to 0.489) | 0.503 (0.477 to 0.531) |
| xnli_bn | cross_family | 1 | 5 | 4 | 0.567 (0.543 to 0.591) | 0.450 (0.413 to 0.486) | 0.312 (0.288 to 0.338) |
| xnli_bn | mixed | 0 | 3 | 2 | 0.973 (0.970 to 0.977) | 0.543 (0.518 to 0.568) | 0.445 (0.421 to 0.470) |
| xnli_bn | mixed | 0 | 3 | 3 | 0.602 (0.584 to 0.620) | 0.584 (0.550 to 0.615) | 0.251 (0.231 to 0.272) |
| xnli_bn | mixed | 0 | 5 | 3 | 0.951 (0.944 to 0.957) | 0.552 (0.522 to 0.579) | 0.426 (0.401 to 0.455) |
| xnli_bn | mixed | 0 | 5 | 4 | 0.687 (0.665 to 0.706) | 0.575 (0.540 to 0.608) | 0.292 (0.268 to 0.318) |
| xnli_bn | mixed | 0 | 5 | 5 | 0.404 (0.379 to 0.427) | 0.630 (0.589 to 0.670) | 0.149 (0.133 to 0.167) |
| xnli_bn | mixed | 0 | 7 | 4 | 0.944 (0.936 to 0.953) | 0.553 (0.521 to 0.581) | 0.422 (0.397 to 0.453) |
| xnli_bn | mixed | 0 | 7 | 5 | 0.745 (0.724 to 0.765) | 0.571 (0.535 to 0.603) | 0.320 (0.294 to 0.348) |
| xnli_bn | mixed | 0 | 7 | 6 | 0.546 (0.518 to 0.572) | 0.600 (0.561 to 0.638) | 0.219 (0.196 to 0.242) |
| xnli_bn | mixed | 0 | 7 | 7 | 0.321 (0.295 to 0.346) | 0.668 (0.623 to 0.712) | 0.107 (0.091 to 0.122) |
| xnli_bn | mixed | 0 | 9 | 5 | 0.942 (0.930 to 0.952) | 0.555 (0.522 to 0.584) | 0.419 (0.392 to 0.450) |
| xnli_bn | mixed | 0 | 9 | 6 | 0.787 (0.764 to 0.807) | 0.566 (0.529 to 0.599) | 0.342 (0.313 to 0.373) |
| xnli_bn | mixed | 0 | 9 | 7 | 0.625 (0.595 to 0.652) | 0.588 (0.549 to 0.624) | 0.258 (0.233 to 0.285) |
| xnli_bn | mixed | 0 | 9 | 8 | 0.467 (0.437 to 0.496) | 0.617 (0.574 to 0.659) | 0.179 (0.156 to 0.202) |
| xnli_bn | mixed | 0 | 9 | 9 | 0.274 (0.248 to 0.300) | 0.697 (0.646 to 0.746) | 0.083 (0.068 to 0.100) |
| xnli_bn | mixed | 1 | 5 | 3 | 0.965 (0.960 to 0.969) | 0.467 (0.440 to 0.494) | 0.514 (0.488 to 0.540) |
| xnli_bn | mixed | 1 | 5 | 4 | 0.648 (0.628 to 0.669) | 0.449 (0.414 to 0.481) | 0.357 (0.334 to 0.384) |
| xnli_bn | mixed | 1 | 7 | 4 | 0.951 (0.944 to 0.958) | 0.491 (0.461 to 0.519) | 0.485 (0.457 to 0.513) |
| xnli_bn | mixed | 1 | 7 | 5 | 0.722 (0.701 to 0.743) | 0.492 (0.459 to 0.525) | 0.367 (0.342 to 0.396) |
| xnli_bn | mixed | 1 | 7 | 6 | 0.483 (0.458 to 0.510) | 0.480 (0.440 to 0.520) | 0.251 (0.228 to 0.277) |
| xnli_bn | mixed | 1 | 9 | 5 | 0.947 (0.938 to 0.956) | 0.506 (0.475 to 0.535) | 0.468 (0.440 to 0.498) |
| xnli_bn | mixed | 1 | 9 | 6 | 0.769 (0.746 to 0.790) | 0.511 (0.476 to 0.544) | 0.376 (0.350 to 0.407) |
| xnli_bn | mixed | 1 | 9 | 7 | 0.591 (0.564 to 0.618) | 0.517 (0.477 to 0.554) | 0.286 (0.261 to 0.314) |
| xnli_bn | mixed | 1 | 9 | 8 | 0.398 (0.370 to 0.426) | 0.507 (0.461 to 0.551) | 0.196 (0.174 to 0.219) |
| xnli_bn (no phi4) | replicas | 0 | 3 | 2 | 0.991 (0.988 to 0.993) | 0.546 (0.523 to 0.568) | 0.450 (0.428 to 0.473) |
| xnli_bn (no phi4) | replicas | 0 | 3 | 3 | 0.973 (0.969 to 0.977) | 0.548 (0.524 to 0.570) | 0.440 (0.418 to 0.463) |
| xnli_bn (no phi4) | replicas | 0 | 5 | 3 | 0.990 (0.987 to 0.993) | 0.546 (0.522 to 0.568) | 0.450 (0.428 to 0.473) |
| xnli_bn (no phi4) | replicas | 0 | 5 | 4 | 0.983 (0.980 to 0.987) | 0.546 (0.523 to 0.569) | 0.446 (0.425 to 0.469) |
| xnli_bn (no phi4) | replicas | 0 | 5 | 5 | 0.960 (0.955 to 0.965) | 0.548 (0.524 to 0.571) | 0.434 (0.412 to 0.456) |
| xnli_bn (no phi4) | replicas | 0 | 7 | 4 | 0.988 (0.984 to 0.991) | 0.548 (0.524 to 0.571) | 0.446 (0.424 to 0.470) |
| xnli_bn (no phi4) | replicas | 0 | 7 | 5 | 0.984 (0.980 to 0.987) | 0.549 (0.524 to 0.572) | 0.444 (0.421 to 0.468) |
| xnli_bn (no phi4) | replicas | 0 | 7 | 6 | 0.974 (0.969 to 0.978) | 0.549 (0.525 to 0.573) | 0.439 (0.417 to 0.462) |
| xnli_bn (no phi4) | replicas | 0 | 7 | 7 | 0.946 (0.940 to 0.952) | 0.552 (0.528 to 0.576) | 0.424 (0.402 to 0.447) |
| xnli_bn (no phi4) | replicas | 0 | 9 | 5 | 0.984 (0.979 to 0.989) | 0.541 (0.517 to 0.565) | 0.452 (0.428 to 0.475) |
| xnli_bn (no phi4) | replicas | 0 | 9 | 6 | 0.983 (0.978 to 0.987) | 0.541 (0.517 to 0.566) | 0.451 (0.427 to 0.474) |
| xnli_bn (no phi4) | replicas | 0 | 9 | 7 | 0.976 (0.970 to 0.980) | 0.542 (0.518 to 0.566) | 0.447 (0.424 to 0.470) |
| xnli_bn (no phi4) | replicas | 0 | 9 | 8 | 0.964 (0.957 to 0.970) | 0.543 (0.519 to 0.567) | 0.440 (0.418 to 0.464) |
| xnli_bn (no phi4) | replicas | 0 | 9 | 9 | 0.929 (0.920 to 0.937) | 0.546 (0.521 to 0.571) | 0.422 (0.400 to 0.445) |
| xnli_bn (no phi4) | replicas | 1 | 3 | 2 | 0.992 (0.989 to 0.994) | 0.534 (0.511 to 0.556) | 0.462 (0.440 to 0.485) |
| xnli_bn (no phi4) | replicas | 1 | 5 | 3 | 0.989 (0.986 to 0.992) | 0.541 (0.518 to 0.563) | 0.454 (0.432 to 0.477) |
| xnli_bn (no phi4) | replicas | 1 | 5 | 4 | 0.976 (0.972 to 0.980) | 0.539 (0.515 to 0.561) | 0.450 (0.429 to 0.473) |
| xnli_bn (no phi4) | replicas | 1 | 7 | 4 | 0.988 (0.984 to 0.991) | 0.549 (0.525 to 0.571) | 0.446 (0.424 to 0.469) |
| xnli_bn (no phi4) | replicas | 1 | 7 | 5 | 0.982 (0.979 to 0.986) | 0.548 (0.524 to 0.571) | 0.444 (0.422 to 0.468) |
| xnli_bn (no phi4) | replicas | 1 | 7 | 6 | 0.965 (0.959 to 0.969) | 0.545 (0.521 to 0.568) | 0.439 (0.417 to 0.462) |
| xnli_bn (no phi4) | replicas | 1 | 9 | 5 | 0.986 (0.982 to 0.990) | 0.547 (0.523 to 0.570) | 0.447 (0.424 to 0.471) |
| xnli_bn (no phi4) | replicas | 1 | 9 | 6 | 0.983 (0.979 to 0.987) | 0.546 (0.522 to 0.570) | 0.446 (0.423 to 0.470) |
| xnli_bn (no phi4) | replicas | 1 | 9 | 7 | 0.976 (0.971 to 0.980) | 0.546 (0.521 to 0.570) | 0.443 (0.421 to 0.467) |
| xnli_bn (no phi4) | replicas | 1 | 9 | 8 | 0.955 (0.948 to 0.961) | 0.542 (0.518 to 0.566) | 0.437 (0.415 to 0.461) |
| xnli_bn (no phi4) | same_family | 0 | 3 | 2 | 0.997 (0.993 to 1.000) | 0.582 (0.550 to 0.612) | 0.417 (0.387 to 0.448) |
| xnli_bn (no phi4) | same_family | 0 | 3 | 3 | 0.749 (0.721 to 0.774) | 0.630 (0.596 to 0.665) | 0.277 (0.250 to 0.304) |
| xnli_bn (no phi4) | same_family | 1 | 3 | 2 | 0.996 (0.995 to 0.998) | 0.470 (0.446 to 0.494) | 0.528 (0.504 to 0.552) |
| xnli_bn (no phi4) | cross_family | 0 | 3 | 2 | 0.977 (0.972 to 0.981) | 0.528 (0.501 to 0.555) | 0.461 (0.436 to 0.488) |
| xnli_bn (no phi4) | cross_family | 0 | 3 | 3 | 0.527 (0.504 to 0.549) | 0.563 (0.526 to 0.598) | 0.230 (0.209 to 0.252) |
| xnli_bn (no phi4) | cross_family | 1 | 3 | 2 | 0.995 (0.993 to 0.997) | 0.376 (0.352 to 0.399) | 0.621 (0.598 to 0.644) |
| xnli_bn (no phi4) | cross_family | 1 | 5 | 3 | 0.974 (0.968 to 0.980) | 0.433 (0.405 to 0.463) | 0.552 (0.523 to 0.580) |
| xnli_bn (no phi4) | cross_family | 1 | 5 | 4 | 0.622 (0.597 to 0.649) | 0.403 (0.367 to 0.437) | 0.371 (0.345 to 0.401) |
| xnli_bn (no phi4) | mixed | 0 | 3 | 2 | 0.980 (0.977 to 0.984) | 0.538 (0.513 to 0.563) | 0.452 (0.428 to 0.477) |
| xnli_bn (no phi4) | mixed | 0 | 3 | 3 | 0.617 (0.598 to 0.634) | 0.567 (0.533 to 0.598) | 0.267 (0.246 to 0.290) |
| xnli_bn (no phi4) | mixed | 0 | 5 | 3 | 0.977 (0.972 to 0.982) | 0.535 (0.506 to 0.562) | 0.454 (0.428 to 0.483) |
| xnli_bn (no phi4) | mixed | 0 | 5 | 4 | 0.715 (0.695 to 0.734) | 0.551 (0.516 to 0.583) | 0.321 (0.297 to 0.349) |
| xnli_bn (no phi4) | mixed | 0 | 5 | 5 | 0.432 (0.407 to 0.457) | 0.591 (0.548 to 0.631) | 0.177 (0.157 to 0.197) |
| xnli_bn (no phi4) | mixed | 0 | 7 | 4 | 0.978 (0.972 to 0.984) | 0.536 (0.506 to 0.565) | 0.453 (0.426 to 0.484) |
| xnli_bn (no phi4) | mixed | 0 | 7 | 5 | 0.783 (0.762 to 0.802) | 0.544 (0.509 to 0.577) | 0.357 (0.330 to 0.388) |
| xnli_bn (no phi4) | mixed | 0 | 7 | 6 | 0.582 (0.554 to 0.609) | 0.565 (0.527 to 0.602) | 0.253 (0.230 to 0.279) |
| xnli_bn (no phi4) | mixed | 0 | 7 | 7 | 0.359 (0.332 to 0.386) | 0.612 (0.563 to 0.660) | 0.139 (0.119 to 0.160) |
| xnli_bn (no phi4) | mixed | 0 | 9 | 5 | 0.979 (0.970 to 0.988) | 0.543 (0.511 to 0.573) | 0.447 (0.418 to 0.479) |
| xnli_bn (no phi4) | mixed | 0 | 9 | 6 | 0.819 (0.796 to 0.842) | 0.537 (0.502 to 0.570) | 0.379 (0.351 to 0.411) |
| xnli_bn (no phi4) | mixed | 0 | 9 | 7 | 0.668 (0.639 to 0.696) | 0.552 (0.514 to 0.589) | 0.299 (0.271 to 0.329) |
| xnli_bn (no phi4) | mixed | 0 | 9 | 8 | 0.499 (0.467 to 0.530) | 0.581 (0.537 to 0.624) | 0.209 (0.185 to 0.234) |
| xnli_bn (no phi4) | mixed | 0 | 9 | 9 | 0.313 (0.284 to 0.341) | 0.629 (0.575 to 0.683) | 0.116 (0.096 to 0.137) |
| xnli_bn (no phi4) | mixed | 1 | 5 | 3 | 0.981 (0.977 to 0.985) | 0.459 (0.433 to 0.487) | 0.530 (0.503 to 0.556) |
| xnli_bn (no phi4) | mixed | 1 | 5 | 4 | 0.666 (0.646 to 0.688) | 0.437 (0.402 to 0.469) | 0.375 (0.351 to 0.403) |
| xnli_bn (no phi4) | mixed | 1 | 7 | 4 | 0.977 (0.971 to 0.982) | 0.479 (0.451 to 0.509) | 0.508 (0.481 to 0.537) |
| xnli_bn (no phi4) | mixed | 1 | 7 | 5 | 0.755 (0.734 to 0.775) | 0.472 (0.438 to 0.505) | 0.398 (0.372 to 0.428) |
| xnli_bn (no phi4) | mixed | 1 | 7 | 6 | 0.518 (0.491 to 0.546) | 0.454 (0.414 to 0.492) | 0.283 (0.259 to 0.309) |
| xnli_bn (no phi4) | mixed | 1 | 9 | 5 | 0.977 (0.969 to 0.984) | 0.492 (0.461 to 0.522) | 0.496 (0.466 to 0.526) |
| xnli_bn (no phi4) | mixed | 1 | 9 | 6 | 0.802 (0.778 to 0.823) | 0.490 (0.456 to 0.523) | 0.409 (0.382 to 0.440) |
| xnli_bn (no phi4) | mixed | 1 | 9 | 7 | 0.633 (0.605 to 0.660) | 0.486 (0.447 to 0.522) | 0.326 (0.298 to 0.356) |
| xnli_bn (no phi4) | mixed | 1 | 9 | 8 | 0.436 (0.406 to 0.466) | 0.475 (0.429 to 0.518) | 0.229 (0.205 to 0.253) |

### Matched coverage (exploratory)

Selective accuracy at coverage 0.5, 0.7 and 0.9, read from the upper concave hull of (coverage, P(correct accept)) over the (n, q) cells of the type with n in 3, 5, 7, 9; points between cells are mixtures of two configurations. n/a: no cell of the type reaches that coverage. Baseline: the single build with the highest dev accuracy on the task, accepting its items in decreasing order of Block A top-letter probability until the coverage is reached.

| Task | f | Type | Max coverage | Sel. acc at 0.5 | at 0.7 | at 0.9 |
|---|---|---|---|---|---|---|
| mnli_en | 0 | replicas | 1.000 | 0.693 (0.677 to 0.711) | 0.693 (0.677 to 0.711) | 0.693 (0.677 to 0.711) |
| mnli_en | 0 | same_family | 0.999 | 0.864 (0.839 to 0.887) | 0.864 (0.839 to 0.887) | 0.819 (0.794 to 0.845) |
| mnli_en | 0 | cross_family | 0.966 | 0.855 (0.828 to 0.880) | 0.839 (0.815 to 0.865) | 0.805 (0.784 to 0.829) |
| mnli_en | 0 | mixed | 0.972 | 0.854 (0.825 to 0.881) | 0.837 (0.812 to 0.863) | 0.801 (0.778 to 0.826) |
| mnli_en | 1 | replicas | 1.000 | 0.686 (0.670 to 0.704) | 0.686 (0.670 to 0.704) | 0.686 (0.670 to 0.704) |
| mnli_en | 1 | same_family | 1.000 | 0.620 (0.601 to 0.640) | 0.620 (0.601 to 0.640) | 0.620 (0.601 to 0.640) |
| mnli_en | 1 | cross_family | 1.000 | 0.678 (0.646 to 0.712) | 0.668 (0.641 to 0.696) | 0.662 (0.638 to 0.688) |
| mnli_en | 1 | mixed | 0.967 | 0.779 (0.750 to 0.813) | 0.775 (0.748 to 0.804) | 0.743 (0.718 to 0.770) |
| snli_en | 0 | replicas | 1.000 | 0.714 (0.696 to 0.733) | 0.714 (0.696 to 0.733) | 0.714 (0.696 to 0.733) |
| snli_en | 0 | same_family | 1.000 | 0.873 (0.851 to 0.894) | 0.873 (0.851 to 0.894) | 0.854 (0.831 to 0.879) |
| snli_en | 0 | cross_family | 0.989 | 0.786 (0.755 to 0.817) | 0.779 (0.749 to 0.809) | 0.746 (0.719 to 0.773) |
| snli_en | 0 | mixed | 0.991 | 0.802 (0.770 to 0.835) | 0.786 (0.757 to 0.816) | 0.765 (0.738 to 0.793) |
| snli_en | 1 | replicas | 1.000 | 0.708 (0.690 to 0.728) | 0.708 (0.690 to 0.728) | 0.708 (0.690 to 0.728) |
| snli_en | 1 | same_family | 1.000 | 0.623 (0.604 to 0.644) | 0.623 (0.604 to 0.644) | 0.623 (0.604 to 0.644) |
| snli_en | 1 | cross_family | 1.000 | 0.620 (0.594 to 0.649) | 0.620 (0.594 to 0.648) | 0.620 (0.594 to 0.647) |
| snli_en | 1 | mixed | 0.988 | 0.721 (0.692 to 0.753) | 0.721 (0.692 to 0.752) | 0.711 (0.684 to 0.740) |
| xnli_bn | 0 | replicas | 0.991 | 0.552 (0.528 to 0.576) | 0.552 (0.528 to 0.576) | 0.552 (0.528 to 0.576) |
| xnli_bn | 0 | same_family | 0.997 | 0.630 (0.596 to 0.665) | 0.630 (0.596 to 0.665) | 0.598 (0.565 to 0.630) |
| xnli_bn | 0 | cross_family | 0.936 | 0.630 (0.591 to 0.667) | 0.594 (0.560 to 0.627) | 0.569 (0.536 to 0.597) |
| xnli_bn | 0 | mixed | 0.973 | 0.609 (0.576 to 0.651) | 0.577 (0.545 to 0.612) | 0.558 (0.526 to 0.587) |
| xnli_bn | 1 | replicas | 0.989 | 0.549 (0.525 to 0.571) | 0.549 (0.525 to 0.571) | 0.549 (0.525 to 0.571) |
| xnli_bn | 1 | same_family | 0.996 | 0.470 (0.446 to 0.494) | 0.470 (0.446 to 0.494) | 0.470 (0.446 to 0.494) |
| xnli_bn | 1 | cross_family | 0.970 | 0.460 (0.431 to 0.489) | 0.460 (0.431 to 0.489) | 0.460 (0.431 to 0.489) |
| xnli_bn | 1 | mixed | 0.965 | 0.517 (0.482 to 0.554) | 0.513 (0.480 to 0.547) | 0.507 (0.476 to 0.537) |
| xnli_bn (no phi4) | 0 | replicas | 0.991 | 0.552 (0.528 to 0.576) | 0.552 (0.528 to 0.576) | 0.552 (0.528 to 0.576) |
| xnli_bn (no phi4) | 0 | same_family | 0.997 | 0.630 (0.596 to 0.665) | 0.630 (0.596 to 0.665) | 0.598 (0.565 to 0.630) |
| xnli_bn (no phi4) | 0 | cross_family | 0.977 | 0.563 (0.526 to 0.598) | 0.545 (0.513 to 0.575) | 0.532 (0.504 to 0.559) |
| xnli_bn (no phi4) | 0 | mixed | 0.980 | 0.582 (0.548 to 0.624) | 0.560 (0.529 to 0.593) | 0.547 (0.517 to 0.577) |
| xnli_bn (no phi4) | 1 | replicas | 0.992 | 0.549 (0.525 to 0.571) | 0.549 (0.525 to 0.571) | 0.549 (0.525 to 0.571) |
| xnli_bn (no phi4) | 1 | same_family | 0.996 | 0.470 (0.446 to 0.494) | 0.470 (0.446 to 0.494) | 0.470 (0.446 to 0.494) |
| xnli_bn (no phi4) | 1 | cross_family | 0.995 | 0.433 (0.405 to 0.463) | 0.433 (0.405 to 0.463) | 0.433 (0.405 to 0.463) |
| xnli_bn (no phi4) | 1 | mixed | 0.981 | 0.492 (0.463 to 0.526) | 0.492 (0.462 to 0.525) | 0.492 (0.462 to 0.523) |
| mnli_en | any | baseline qwen2.5-14b-q4 (full acc 0.833) | 1.000 | 0.942 (0.920 to 0.960) | 0.919 (0.898 to 0.937) | 0.861 (0.837 to 0.884) |
| snli_en | any | baseline qwen2.5-14b-q4 (full acc 0.837) | 1.000 | 0.962 (0.944 to 0.978) | 0.924 (0.904 to 0.947) | 0.870 (0.848 to 0.894) |
| xnli_bn | any | baseline qwen2.5-14b-q4 (full acc 0.614) | 1.000 | 0.750 (0.712 to 0.790) | 0.680 (0.644 to 0.714) | 0.634 (0.600 to 0.664) |
| xnli_bn (no phi4) | any | baseline qwen2.5-14b-q4 (full acc 0.614) | 1.000 | 0.750 (0.712 to 0.790) | 0.680 (0.644 to 0.714) | 0.634 (0.600 to 0.664) |

## 2. Is agreement informative (exploratory)

Honest members only (f = 0). All agree: every member gives the same label, no abstentions. Otherwise the committee answer is the plurality with ties broken by the member with the highest dev accuracy (replicas of one build in member order). Averages over the member sets of the type.

| Task | Type | n | Sets | Share all agree | Acc when all agree (95% CI) | Acc otherwise (95% CI) |
|---|---|---|---|---|---|---|
| mnli_en | replicas | 3 | 126 | 0.984 | 0.691 (0.674 to 0.708) | 0.472 (0.412 to 0.530) |
| mnli_en | replicas | 5 | 126 | 0.976 | 0.691 (0.674 to 0.708) | 0.478 (0.403 to 0.550) |
| mnli_en | same_family | 3 | 1 | 0.809 | 0.864 (0.839 to 0.887) | 0.424 (0.356 to 0.500) |
| mnli_en | cross_family | 3 | 74 | 0.461 | 0.842 (0.816 to 0.868) | 0.670 (0.652 to 0.692) |
| mnli_en | cross_family | 5 | 24 | 0.285 | 0.880 (0.845 to 0.909) | 0.758 (0.734 to 0.785) |
| mnli_en | mixed | 3 | 45 | 0.567 | 0.815 (0.792 to 0.839) | 0.583 (0.567 to 0.601) |
| mnli_en | mixed | 5 | 126 | 0.357 | 0.863 (0.834 to 0.889) | 0.701 (0.679 to 0.726) |
| snli_en | replicas | 3 | 126 | 0.985 | 0.699 (0.681 to 0.718) | 0.472 (0.411 to 0.536) |
| snli_en | replicas | 5 | 126 | 0.976 | 0.704 (0.686 to 0.723) | 0.469 (0.391 to 0.547) |
| snli_en | same_family | 3 | 1 | 0.863 | 0.873 (0.851 to 0.894) | 0.423 (0.352 to 0.509) |
| snli_en | cross_family | 3 | 74 | 0.488 | 0.779 (0.749 to 0.810) | 0.647 (0.626 to 0.669) |
| snli_en | cross_family | 5 | 24 | 0.318 | 0.797 (0.758 to 0.837) | 0.708 (0.678 to 0.739) |
| snli_en | mixed | 3 | 45 | 0.584 | 0.775 (0.748 to 0.803) | 0.603 (0.587 to 0.619) |
| snli_en | mixed | 5 | 126 | 0.372 | 0.802 (0.768 to 0.836) | 0.690 (0.665 to 0.716) |
| xnli_bn | replicas | 3 | 126 | 0.973 | 0.547 (0.524 to 0.570) | 0.325 (0.274 to 0.374) |
| xnli_bn | replicas | 5 | 126 | 0.960 | 0.548 (0.524 to 0.571) | 0.379 (0.319 to 0.434) |
| xnli_bn | same_family | 3 | 1 | 0.749 | 0.630 (0.596 to 0.665) | 0.434 (0.373 to 0.494) |
| xnli_bn | cross_family | 3 | 74 | 0.492 | 0.611 (0.575 to 0.646) | 0.507 (0.483 to 0.530) |
| xnli_bn | cross_family | 5 | 24 | 0.328 | 0.685 (0.639 to 0.730) | 0.520 (0.486 to 0.550) |
| xnli_bn | mixed | 3 | 45 | 0.602 | 0.584 (0.550 to 0.615) | 0.481 (0.462 to 0.499) |
| xnli_bn | mixed | 5 | 126 | 0.404 | 0.630 (0.589 to 0.670) | 0.500 (0.470 to 0.527) |
| xnli_bn (no phi4) | replicas | 3 | 126 | 0.973 | 0.548 (0.524 to 0.570) | 0.324 (0.274 to 0.374) |
| xnli_bn (no phi4) | replicas | 5 | 126 | 0.960 | 0.548 (0.524 to 0.571) | 0.379 (0.319 to 0.434) |
| xnli_bn (no phi4) | same_family | 3 | 1 | 0.749 | 0.630 (0.596 to 0.665) | 0.434 (0.373 to 0.494) |
| xnli_bn (no phi4) | cross_family | 3 | 44 | 0.527 | 0.563 (0.526 to 0.598) | 0.492 (0.467 to 0.517) |
| xnli_bn (no phi4) | mixed | 3 | 39 | 0.617 | 0.567 (0.533 to 0.598) | 0.493 (0.473 to 0.511) |
| xnli_bn (no phi4) | mixed | 5 | 126 | 0.432 | 0.591 (0.548 to 0.631) | 0.494 (0.463 to 0.522) |

## 3. R4, exploratory sizing rule

R4 was designed after the results. It is not one of the pre-registered candidate rules, so the pre-registered statement that no rule is usable stands.

R4: each honest member keeps its own accuracy on the predicted task. Errors follow a Gaussian copula: member j errs when its latent normal falls below the quantile of its error rate, and the latent correlation of each member pair is the tetrachoric correlation of the two error indicators on MNLI (capped at 0.999). When the matrix is not positive definite it is shrunk toward the identity (largest shrink used: 0.01). A member that errs picks the first wrong label, the second wrong label or a parse failure (abstention) from its build's Block A MNLI distribution given the gold label; the choice uses a second latent normal vector with the same correlation matrix, so correlated members tend to pick the same wrong label. Gold labels are drawn from the task's label frequencies. 2000 Monte Carlo draws per member set, then the pre-registered adversary rule. Fitted on MNLI: the correlations and the wrong-label distributions. SNLI and Bangla are test sets.

Same grid and metric as the sizing study: MAE of P(wrong accept) and P(no quorum) over every grid cell with data, bootstrap CI over items for the empirical side.

| Task | Role | Rule | Cells | MAE (95% CI) | MAE wrong accept | MAE no quorum |
|---|---|---|---|---|---|---|
| mnli_en | fit | R1 | 127 | 0.2437 (0.236 to 0.251) | 0.1728 | 0.3146 |
| mnli_en | fit | R2 | 127 | 0.2032 (0.200 to 0.209) | 0.2868 | 0.1195 |
| mnli_en | fit | R3 | 127 | 0.0840 (0.078 to 0.093) | 0.0866 | 0.0815 |
| mnli_en | fit | R4 | 127 | 0.0142 (0.010 to 0.023) | 0.0134 | 0.0149 |
| snli_en | test | R1 | 127 | 0.2558 (0.247 to 0.264) | 0.1838 | 0.3277 |
| snli_en | test | R2 | 127 | 0.2063 (0.203 to 0.212) | 0.2897 | 0.1228 |
| snli_en | test | R3 | 127 | 0.0990 (0.091 to 0.109) | 0.0995 | 0.0984 |
| snli_en | test | R4 | 127 | 0.0348 (0.029 to 0.044) | 0.0300 | 0.0396 |
| xnli_bn | test | R1 | 127 | 0.3511 (0.342 to 0.362) | 0.2574 | 0.4449 |
| xnli_bn | test | R2 | 127 | 0.1896 (0.183 to 0.196) | 0.2518 | 0.1275 |
| xnli_bn | test | R3 | 127 | 0.1640 (0.156 to 0.175) | 0.1527 | 0.1752 |
| xnli_bn | test | R4 | 127 | 0.0480 (0.043 to 0.058) | 0.0383 | 0.0578 |
| xnli_bn (no phi4) | test | R1 | 119 | 0.3739 (0.364 to 0.386) | 0.2769 | 0.4709 |
| xnli_bn (no phi4) | test | R2 | 119 | 0.1960 (0.190 to 0.203) | 0.2587 | 0.1333 |
| xnli_bn (no phi4) | test | R3 | 119 | 0.1809 (0.173 to 0.192) | 0.1698 | 0.1920 |
| xnli_bn (no phi4) | test | R4 | 119 | 0.0643 (0.059 to 0.075) | 0.0532 | 0.0753 |

| Task | Type | Cells | R1 | R2 | R3 | R4 |
|---|---|---|---|---|---|---|
| mnli_en | replicas | 52 | 0.3815 | 0.1975 | 0.1239 | 0.0076 |
| mnli_en | same_family | 5 | 0.1513 | 0.2482 | 0.0383 | 0.0055 |
| mnli_en | cross_family | 19 | 0.1125 | 0.2062 | 0.0409 | 0.0167 |
| mnli_en | mixed | 51 | 0.1612 | 0.2034 | 0.0640 | 0.0208 |
| snli_en | replicas | 52 | 0.3617 | 0.2011 | 0.1168 | 0.0074 |
| snli_en | same_family | 5 | 0.1438 | 0.2461 | 0.0415 | 0.0114 |
| snli_en | cross_family | 19 | 0.1524 | 0.2072 | 0.0739 | 0.0532 |
| snli_en | mixed | 51 | 0.1972 | 0.2073 | 0.0957 | 0.0581 |
| xnli_bn | replicas | 52 | 0.4763 | 0.1706 | 0.1750 | 0.0055 |
| xnli_bn | same_family | 5 | 0.2246 | 0.2028 | 0.0763 | 0.0111 |
| xnli_bn | cross_family | 19 | 0.1917 | 0.1959 | 0.1139 | 0.0604 |
| xnli_bn | mixed | 51 | 0.2953 | 0.2054 | 0.1800 | 0.0904 |
| xnli_bn (no phi4) | replicas | 52 | 0.4762 | 0.1705 | 0.1749 | 0.0052 |
| xnli_bn (no phi4) | same_family | 5 | 0.2246 | 0.2028 | 0.0763 | 0.0170 |
| xnli_bn (no phi4) | cross_family | 11 | 0.1998 | 0.2219 | 0.1357 | 0.0957 |
| xnli_bn (no phi4) | mixed | 51 | 0.3218 | 0.2158 | 0.2070 | 0.1223 |

## 4. n = 5 with q = 4 and q = 5 (exploratory)

| Task | Type | f | q | Coverage (95% CI) | Selective accuracy (95% CI) | Wrong accept (95% CI) |
|---|---|---|---|---|---|---|
| mnli_en | replicas | 0 | 4 | 0.994 (0.993 to 0.996) | 0.687 (0.671 to 0.704) | 0.311 (0.294 to 0.327) |
| mnli_en | replicas | 0 | 5 | 0.976 (0.972 to 0.979) | 0.691 (0.674 to 0.708) | 0.301 (0.285 to 0.318) |
| mnli_en | replicas | 1 | 4 | 0.988 (0.986 to 0.991) | 0.678 (0.661 to 0.695) | 0.319 (0.302 to 0.335) |
| mnli_en | cross_family | 0 | 4 | 0.662 (0.638 to 0.688) | 0.847 (0.822 to 0.873) | 0.101 (0.084 to 0.119) |
| mnli_en | cross_family | 0 | 5 | 0.285 (0.259 to 0.308) | 0.880 (0.845 to 0.909) | 0.034 (0.025 to 0.045) |
| mnli_en | cross_family | 1 | 4 | 0.451 (0.428 to 0.474) | 0.683 (0.648 to 0.720) | 0.143 (0.125 to 0.161) |
| mnli_en | mixed | 0 | 4 | 0.668 (0.649 to 0.687) | 0.822 (0.798 to 0.847) | 0.119 (0.102 to 0.135) |
| mnli_en | mixed | 0 | 5 | 0.357 (0.335 to 0.379) | 0.863 (0.834 to 0.889) | 0.049 (0.039 to 0.060) |
| mnli_en | mixed | 1 | 4 | 0.537 (0.519 to 0.556) | 0.686 (0.656 to 0.718) | 0.169 (0.151 to 0.186) |
| snli_en | replicas | 0 | 4 | 0.995 (0.993 to 0.996) | 0.700 (0.682 to 0.719) | 0.299 (0.280 to 0.316) |
| snli_en | replicas | 0 | 5 | 0.976 (0.972 to 0.979) | 0.704 (0.686 to 0.723) | 0.289 (0.270 to 0.307) |
| snli_en | replicas | 1 | 4 | 0.988 (0.986 to 0.991) | 0.688 (0.670 to 0.707) | 0.308 (0.290 to 0.326) |
| snli_en | cross_family | 0 | 4 | 0.695 (0.672 to 0.718) | 0.780 (0.751 to 0.811) | 0.153 (0.131 to 0.172) |
| snli_en | cross_family | 0 | 5 | 0.318 (0.295 to 0.342) | 0.797 (0.758 to 0.837) | 0.065 (0.051 to 0.077) |
| snli_en | cross_family | 1 | 4 | 0.502 (0.480 to 0.526) | 0.608 (0.571 to 0.648) | 0.197 (0.175 to 0.218) |
| snli_en | mixed | 0 | 4 | 0.701 (0.683 to 0.720) | 0.776 (0.750 to 0.804) | 0.157 (0.138 to 0.175) |
| snli_en | mixed | 0 | 5 | 0.372 (0.350 to 0.393) | 0.802 (0.768 to 0.836) | 0.073 (0.060 to 0.086) |
| snli_en | mixed | 1 | 4 | 0.563 (0.545 to 0.581) | 0.639 (0.606 to 0.674) | 0.203 (0.183 to 0.223) |
| xnli_bn | replicas | 0 | 4 | 0.983 (0.980 to 0.987) | 0.546 (0.523 to 0.569) | 0.446 (0.425 to 0.469) |
| xnli_bn | replicas | 0 | 5 | 0.960 (0.955 to 0.965) | 0.548 (0.524 to 0.571) | 0.434 (0.412 to 0.456) |
| xnli_bn | replicas | 1 | 4 | 0.976 (0.972 to 0.980) | 0.539 (0.515 to 0.561) | 0.450 (0.429 to 0.473) |
| xnli_bn | cross_family | 0 | 4 | 0.608 (0.580 to 0.633) | 0.611 (0.573 to 0.647) | 0.236 (0.213 to 0.261) |
| xnli_bn | cross_family | 0 | 5 | 0.328 (0.301 to 0.353) | 0.685 (0.639 to 0.730) | 0.103 (0.086 to 0.120) |
| xnli_bn | cross_family | 1 | 4 | 0.567 (0.543 to 0.591) | 0.450 (0.413 to 0.486) | 0.312 (0.288 to 0.338) |
| xnli_bn | mixed | 0 | 4 | 0.687 (0.665 to 0.706) | 0.575 (0.540 to 0.608) | 0.292 (0.268 to 0.318) |
| xnli_bn | mixed | 0 | 5 | 0.404 (0.379 to 0.427) | 0.630 (0.589 to 0.670) | 0.149 (0.133 to 0.167) |
| xnli_bn | mixed | 1 | 4 | 0.648 (0.628 to 0.669) | 0.449 (0.414 to 0.481) | 0.357 (0.334 to 0.384) |
| xnli_bn (no phi4) | replicas | 0 | 4 | 0.983 (0.980 to 0.987) | 0.546 (0.523 to 0.569) | 0.446 (0.425 to 0.469) |
| xnli_bn (no phi4) | replicas | 0 | 5 | 0.960 (0.955 to 0.965) | 0.548 (0.524 to 0.571) | 0.434 (0.412 to 0.456) |
| xnli_bn (no phi4) | replicas | 1 | 4 | 0.976 (0.972 to 0.980) | 0.539 (0.515 to 0.561) | 0.450 (0.429 to 0.473) |
| xnli_bn (no phi4) | cross_family | 1 | 4 | 0.622 (0.597 to 0.649) | 0.403 (0.367 to 0.437) | 0.371 (0.345 to 0.401) |
| xnli_bn (no phi4) | mixed | 0 | 4 | 0.715 (0.695 to 0.734) | 0.551 (0.516 to 0.583) | 0.321 (0.297 to 0.349) |
| xnli_bn (no phi4) | mixed | 0 | 5 | 0.432 (0.407 to 0.457) | 0.591 (0.548 to 0.631) | 0.177 (0.157 to 0.197) |
| xnli_bn (no phi4) | mixed | 1 | 4 | 0.666 (0.646 to 0.688) | 0.437 (0.402 to 0.469) | 0.375 (0.351 to 0.403) |

Cross-family n = 5 with f = 0 uses one build from each of the 5 families; same-family has no n = 5 committee at f = 0. Without phi4, cross-family has 4 families and no n = 5 committee at f = 0.
