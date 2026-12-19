:orphan:

.. only:: (mwagent) and errata_preview

   .. _err-2026-047-echo-request-malformed-reply:

   ERR-2026-047: Malformed monitoring replies can prevent later targets from being checked
   =======================================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   When one target of a MonitorWare Echo Request service sends a malformed
   reply, the service ends its whole polling pass instead of only failing that
   target.

   Affected products
   -----------------

   The following released service builds are confirmed affected:

   - **MonitorWare** **Agent:** ``26.11.0.693``, ``26.12.0.694``, and
     ``26.12.1.695``

   These are the affected releases confirmed so far. They do not establish the
   earliest affected release, and other versions may also be affected. Only
   configurations that use the feature described above are affected.

   Impact
   ------

   An affected target can prevent subsequent targets in the same monitoring
   instance from being checked, delaying or suppressing monitoring status and
   alerts.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if a MonitorWare Echo Request service checks several
   targets.

   Workarounds
   -----------

   Remove or isolate an untrusted or malfunctioning target in a separate
   monitoring instance, and independently verify later target status until a
   corrected build is available.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
