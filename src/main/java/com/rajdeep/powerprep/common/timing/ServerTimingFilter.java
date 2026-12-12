package com.rajdeep.powerprep.common.timing;

import jakarta.servlet.FilterChain;
import jakarta.servlet.ServletException;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import org.springframework.core.Ordered;
import org.springframework.core.annotation.Order;
import org.springframework.stereotype.Component;
import org.springframework.web.filter.OncePerRequestFilter;
import org.springframework.web.util.ContentCachingResponseWrapper;

import java.io.IOException;

/**
 * Adds a Server-Timing header to every /api response: time in the database, time waiting for a connection,
 * time in our own code, and the total. Browser dev tools show it (Network, then Timing), so the owner can tell
 * whether a slow page is the database, the app, or the trip over the network.
 * It holds no user data. The numbers cover only the time inside the server.
 */
@Component
@Order(Ordered.HIGHEST_PRECEDENCE + 10)
class ServerTimingFilter extends OncePerRequestFilter {
    @Override
    protected boolean shouldNotFilter(HttpServletRequest req) {
        return !req.getRequestURI().startsWith("/api/");
    }

    @Override
    protected void doFilterInternal(HttpServletRequest req, HttpServletResponse res, FilterChain chain)
            throws ServletException, IOException {
        long begin = System.nanoTime();
        RequestTiming timing = RequestTiming.start();
        ContentCachingResponseWrapper wrapper = new ContentCachingResponseWrapper(res);
        try {
            chain.doFilter(req, wrapper);
        } finally {
            RequestTiming.end();
            if (!res.isCommitted()) {
                res.setHeader("Server-Timing", timing.header(System.nanoTime() - begin));
            }
            wrapper.copyBodyToResponse();
        }
    }
}
