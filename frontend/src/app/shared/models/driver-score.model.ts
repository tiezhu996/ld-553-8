export interface DriverScore {
  driverId: number;
  driverName: string;
  avgRating: number;
  complaintCount: number;
  comprehensiveScore: number;
  needsTalk: boolean;
}

export interface Complaint {
  id: number;
  driver: number;
  order?: number;
  type: string;
  description: string;
  created_at: string;
}

export interface DriverScoreStats {
  avgDriverScore: number;
  talkCount: number;
}
