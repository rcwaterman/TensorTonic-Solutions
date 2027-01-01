def cumulative_returns(returns: list) -> list:
    """
    Returns the compounded cumulative return after every period.
    """
    w_t = 1.0
    cum_ret = []
    for i, ret in enumerate(returns):
        w_t = w_t*(1+ret)
        cum_ret.append(w_t-1)
    return cum_ret