from django.core.management.base import BaseCommand
from octofit_tracker.models import User, Team, Activity, Leaderboard, Workout
from datetime import date


class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **kwargs):
        # Clear existing data
        User.objects.all().delete()
        Team.objects.all().delete()
        Activity.objects.all().delete()
        Leaderboard.objects.all().delete()
        Workout.objects.all().delete()

        # Create users (superheroes)
        users = [
            User(name='Tony Stark', email='tony@avengers.com', password='ironman123'),
            User(name='Steve Rogers', email='steve@avengers.com', password='cap123'),
            User(name='Natasha Romanoff', email='natasha@avengers.com', password='widow123'),
            User(name='Bruce Wayne', email='bruce@dcheroes.com', password='batman123'),
            User(name='Diana Prince', email='diana@dcheroes.com', password='wonder123'),
            User(name='Clark Kent', email='clark@dcheroes.com', password='superman123'),
        ]
        for user in users:
            user.save()
        self.stdout.write(self.style.SUCCESS(f'Created {len(users)} users'))

        # Create teams
        marvel_members = [u.name for u in User.objects.filter(email__endswith='@avengers.com')]
        dc_members = [u.name for u in User.objects.filter(email__endswith='@dcheroes.com')]

        team_marvel = Team(name='Team Marvel', members=marvel_members)
        team_marvel.save()
        team_dc = Team(name='Team DC', members=dc_members)
        team_dc.save()
        self.stdout.write(self.style.SUCCESS('Created 2 teams'))

        # Create activities
        activities_data = [
            Activity(user='Tony Stark', activity_type='Running', duration=30.0, date=date(2024, 1, 10)),
            Activity(user='Steve Rogers', activity_type='Weightlifting', duration=45.0, date=date(2024, 1, 10)),
            Activity(user='Natasha Romanoff', activity_type='Yoga', duration=60.0, date=date(2024, 1, 11)),
            Activity(user='Bruce Wayne', activity_type='Martial Arts', duration=90.0, date=date(2024, 1, 11)),
            Activity(user='Diana Prince', activity_type='Sword Training', duration=75.0, date=date(2024, 1, 12)),
            Activity(user='Clark Kent', activity_type='Flying', duration=20.0, date=date(2024, 1, 12)),
        ]
        for activity in activities_data:
            activity.save()
        self.stdout.write(self.style.SUCCESS(f'Created {len(activities_data)} activities'))

        # Create leaderboard entries
        leaderboard_data = [
            Leaderboard(user='Steve Rogers', score=950),
            Leaderboard(user='Diana Prince', score=900),
            Leaderboard(user='Bruce Wayne', score=880),
            Leaderboard(user='Natasha Romanoff', score=860),
            Leaderboard(user='Tony Stark', score=820),
            Leaderboard(user='Clark Kent', score=800),
        ]
        for entry in leaderboard_data:
            entry.save()
        self.stdout.write(self.style.SUCCESS(f'Created {len(leaderboard_data)} leaderboard entries'))

        # Create workouts
        workouts_data = [
            Workout(
                name='Iron Man Endurance',
                description='High-intensity cardio and strength training inspired by Tony Stark.',
                exercises=['Running 5km', 'Push-ups 3x20', 'Pull-ups 3x10', 'Plank 3x60s'],
            ),
            Workout(
                name='Captain America Strength',
                description='Classic strength training routine from the super soldier himself.',
                exercises=['Deadlift 4x8', 'Squat 4x10', 'Bench Press 4x8', 'Shield Throws 3x15'],
            ),
            Workout(
                name='Black Widow Agility',
                description='Agility and flexibility training inspired by Natasha Romanoff.',
                exercises=['Yoga 30min', 'Handstand Push-ups 3x5', 'Acrobatics 20min', 'Core Circuit 3x20'],
            ),
            Workout(
                name='Batman Combat Training',
                description='Full body martial arts and strength conditioning.',
                exercises=['Martial Arts 45min', 'Rock Climbing 30min', 'Weighted Pull-ups 4x8', 'Obstacle Course 20min'],
            ),
        ]
        for workout in workouts_data:
            workout.save()
        self.stdout.write(self.style.SUCCESS(f'Created {len(workouts_data)} workouts'))

        self.stdout.write(self.style.SUCCESS('Database populated successfully!'))
