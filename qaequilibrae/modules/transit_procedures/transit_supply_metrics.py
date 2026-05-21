from typing import List, Optional

import pandas as pd


class SupplyMetrics:
    """Loads all data required for the computation of supply metrics and
    computes unfiltered metrics at instantiation.

    The behavior of time filtering consists of setting to instant zero
    whenever *from_time* is not provided and the end of simulation when
    *to_time* is not provided"""

    def __init__(self, project):
        """
        :param project: AequilibraE project we want to compute the metrics for
        """

        rt_sql = """Select route_id, route, agency_id, route_type, seated_capacity s_capacity, total_capacity t_capacity from routes"""

        patt_sql = """Select pattern_id, route_id, seated_capacity s_capacity, total_capacity t_capacity from routes"""

        stop_sql = """Select stop_id, stop, name stop_name, agency_id, route_type, zone_id from stops"""

        stop_pat_sql = """Select pattern_id, cast(from_stop as text) stop_id from route_links
                        UNION ALL
                        Select pattern_id, cast(to_stop as text) stop_id from route_links"""

        trip_sql = """select trip_id, pattern_id from trips"""

        trp_sch_sql = """Select trip_id, seq stop_order, arrival/60 arrival, departure/60 departure
                        from trips_schedule"""

        trp_pat_lnk_sql = """select pattern_id, seq stop_order, cast(from_stop as text) from_stop, 
                             cast(to_stop as text) to_stop from route_links"""

        with project.transit_connection as conn:
            self.__raw_routes = pd.read_sql(rt_sql, conn).fillna(0)
            self.__raw_patterns = pd.read_sql(patt_sql, conn).fillna(0)
            self.__raw_stops = pd.read_sql(stop_sql, conn)

            self.__raw_stop_pattern = pd.read_sql(stop_pat_sql, conn).drop_duplicates()
            self.__raw_stop_pattern = self.__raw_stop_pattern.merge(self.__raw_stops, on="stop_id", how="left")
            self.__raw_stop_pattern.fillna(0, inplace=True)

            self.__raw_trips = pd.read_sql(trip_sql, conn).fillna(0)
            self.__raw_trips = self.__raw_trips.merge(
                self.__raw_patterns[["pattern_id", "route_id", "s_capacity", "t_capacity"]], on="pattern_id"
            )

            self.__trip_schedule = pd.read_sql(trp_sch_sql, conn)

            self.__pattern_links = pd.read_sql(trp_pat_lnk_sql, conn)
            cols = ["pattern_id", "stop_order", "from_node", "to_node"]
            self.__pattern_links.columns = cols

        self.__distribute_time_stamps()
        self.__compute_stop_order()
        self.__correct_capacities()

        self.__stops = self.__raw_stops.copy(True)
        self._stop_pattern = self.__raw_stop_pattern.copy(True)

        self.__routes = self.__compute_route_metrics(self.__raw_trips, self.__raw_routes)
        self.__patterns = self.__compute_pattern_metrics(self.__raw_trips, self.__raw_patterns)
        self.__stops = self.__compute_stop_metrics(self.__patterns, self.__raw_stops)
        self.__zones = self.__compute_zones_metrics(self.__patterns)

    def stop_metrics(
        self,
        from_minute: Optional[int] = None,
        to_minute: Optional[int] = None,
        routes: Optional[List[int]] = None,
        patterns: Optional[List[int]] = None,
        stops: Optional[List[int]] = None,
    ) -> pd.DataFrame:
        """Returns a dataframe with all supported supply metrics for stops.

        Capacities correspond to the sum of the capacities of all vehicles
        for all trips that went through the stop.

        :param from_minute: (`Optional`) Start of time window to compute metrics for
        :param to_minute: (`Optional`) End of time window to compute metrics for
        :param patterns: (`Optional`) List of patterns to consider
        :param routes: (`Optional`) List of routes to consider
        :param stops: (`Optional`) List of stops to consider

        :return: stop_metrics (`pd.DataFrame`)

        """
        pass

    def pattern_metrics(
        self,
        from_minute: Optional[int] = None,
        to_minute: Optional[int] = None,
        patterns: Optional[List[int]] = None,
        routes: Optional[List[int]] = None,
        stops: Optional[List[int]] = None,
    ) -> pd.DataFrame:
        """Returns a dataframe with all supported supply metrics for Patterns.

        Capacities correspond to the sum of the capacities of all vehicles
        for all trips for each pattern

        :param from_minute: (`Optional`) Start of time window to compute metrics for
        :param to_minute: (`Optional`) End of time window to compute metrics for
        :param patterns: (`Optional`) List of patterns to consider
        :param routes: (`Optional`) List of routes to consider
        :param stops: (`Optional`) List of stops to consider

        :return: pattern_metrics (`pd.DataFrame`)

        """
        pass

    def route_metrics(
        self,
        from_minute: Optional[int] = None,
        to_minute: Optional[int] = None,
        patterns: Optional[List[int]] = None,
        routes: Optional[List[int]] = None,
        stops: Optional[List[int]] = None,
    ) -> pd.DataFrame:
        """Returns a dataframe with all supported supply metrics for Routes.

        Capacities correspond to the sum of the capacities of all vehicles
        for all trips fort each route

        :param from_minute: (`Optional`) Start of time window to compute metrics for
        :param to_minute: (`Optional`) End of time window to compute metrics for
        :param patterns: (`Optional`) List of patterns to consider
        :param routes: (`Optional`) List of routes to consider
        :param stops: (`Optional`) List of stops to consider

        :return: route_metrics (`pd.DataFrame`)
        """
        pass

    def zone_metrics(
        self,
        from_minute: Optional[int] = None,
        to_minute: Optional[int] = None,
        routes: Optional[List[int]] = None,
        patterns: Optional[List[int]] = None,
        stops: Optional[List[int]] = None,
    ) -> pd.DataFrame:
        """Computes metrics for all stop within each zone. Allows constraining to a given
        time interval, set of routes, set of patterns and/or transit agency.

        All parameters are optional.

        :param from_minute: Start of the interval for computation. Zero if not provided
        :param to_minute: End of the interval for computation. Maximum time from the dataset if not provided
        :param stops: List of stops we want to compute data for
        :param patterns: List of pattern_id to consider in the computation
        :param routes: List of route_id to consider in the computation

        :return: Statistics DataFrame
        """
        pass

    @staticmethod
    def list_stop_metrics():
        """Helper method to identify metrics available for transit stops.
        Capacities correspond to the sum of the capacities of all vehicles
        for all trips that went through the stop

        :return: Lists of metrics available for stops
        """
        pass

    @staticmethod
    def list_pattern_metrics():
        """Helper method to identify metrics available for transit patterns.
        Capacities correspond to the sum of the capacities of all vehicles
        for all trips for each pattern

        :return: Lists of metrics available for patterns
        """
        pass

    @staticmethod
    def list_route_metrics():
        """Helper method to identify metrics available for transit routes
        Capacities correspond to the sum of the capacities of all vehicles
        for all trips for each route

        :return: Lists of metrics available for routes
        """
        pass

    @staticmethod
    def list_zone_metrics():
        """Returns list of metrics available for traffic analysis zones

        :return: Lists of metrics available for zones
        """
        pass



    def __correct_capacities(self):
        """Brings capacities from patterns down to patterns and then trips when those are not available"""
        pass






