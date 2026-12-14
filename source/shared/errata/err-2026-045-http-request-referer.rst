:orphan:

.. only:: (mwagent or eventreporter) and errata_preview

   .. _err-2026-045-http-request-referer:

   ERR-2026-045: Unexpected headers in templated HTTP requests
   ===========================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   When the HTTP Request action uses event properties in its Referer, line
   breaks in that event data are kept and can add further headers to the
   request.

   Affected products
   -----------------

   The following released service builds are confirmed affected:

   - **MonitorWare** **Agent:** ``26.11.0.693``, ``26.12.0.694``, and
     ``26.12.1.695``
   - **EventReporter:** ``26.11.0.613``, ``26.12.0.614``, and ``26.12.1.615``

   These are the affected releases confirmed so far. They do not establish the
   earliest affected release, and other versions may also be affected. Only
   configurations that use the feature described above are affected.

   Impact
   ------

   Crafted event data can alter headers sent to the configured HTTP
   destination; the effect depends on how that destination interprets them.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if an HTTP Request action uses event property placeholders
   in its Referer.

   Workarounds
   -----------

   Use a fixed Referer that contains no event properties, or disable the
   affected HTTP Request action until an updated build is available.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
